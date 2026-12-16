using System.Text.Json;
using GYM_MANAGEMENT_SYSTEM.Models;
using GYM_MANAGEMENT_SYSTEM.Repositories;
using GYM_MANAGEMENT_SYSTEM.ViewModels;
using Microsoft.AspNetCore.Identity;

namespace GYM_MANAGEMENT_SYSTEM.Services
{
    public class FaceProfileService : IFaceProfileService
    {
        private readonly IFaceProfileRepository _repository;
        private readonly UserManager<ApplicationUser> _userManager;
        private readonly IMembershipRepository _membershipRepository;

        public FaceProfileService(
            IFaceProfileRepository repository,
            UserManager<ApplicationUser> userManager,
            IMembershipRepository membershipRepository)
        {
            _repository = repository;
            _userManager = userManager;
            _membershipRepository = membershipRepository;
        }

        public async Task SaveFaceAsync(string userId, float[] descriptor)
        {
            if (descriptor == null || descriptor.Length == 0)
            {
                throw new InvalidOperationException("Không nhận được dữ liệu khuôn mặt hợp lệ. Vui lòng thử lại.");
            }

            if (!await CanUseFaceAsync(userId))
                throw new InvalidOperationException("Khách hàng cần có gói tập đang hoạt động để đăng ký khuôn mặt.");

            var profile = new FaceProfile
            {
                UserId = userId,
                DescriptorJson = JsonSerializer.Serialize(descriptor)
            };

            await _repository.UpsertAsync(profile);
        }

        public async Task<bool> HasFaceProfileAsync(string userId)
        {
            var profile = await _repository.GetByUserIdAsync(userId);
            return profile != null;
        }

        public async Task<IEnumerable<KioskFaceProfileViewModel>> GetAllForKioskAsync()
        {
            var profiles = await _repository.GetAllAsync();

            var result = new List<KioskFaceProfileViewModel>();
            foreach (var profile in profiles)
            {
                if (!await CanUseFaceAsync(profile.UserId)) continue;
                result.Add(new KioskFaceProfileViewModel
                {
                    UserId = profile.UserId,
                    FullName = profile.ApplicationUser?.FullName ?? "N/A",
                    Descriptor = JsonSerializer.Deserialize<float[]>(profile.DescriptorJson) ?? Array.Empty<float>()
                });
            }
            return result;
        }

        public async Task<float[]?> GetDescriptorAsync(string userId)
        {
            var profile = await _repository.GetByUserIdAsync(userId);
            if (profile == null)
            {
                return null;
            }

            if (!await CanUseFaceAsync(userId)) return null;

            return JsonSerializer.Deserialize<float[]>(profile.DescriptorJson);
        }

        public async Task<IEnumerable<FaceEnrollableUserViewModel>> GetEnrollableUsersAsync()
        {
            var allUsers = _userManager.Users.ToList();
            var enrolledUserIds = (await _repository.GetAllAsync())
                .Select(p => p.UserId)
                .ToHashSet();

            var result = new List<FaceEnrollableUserViewModel>();

            foreach (var user in allUsers)
            {
                var roles = await _userManager.GetRolesAsync(user);
                var isTrainer = roles.Contains("Trainer");
                var isMember = roles.Contains("Member");
                if (!isTrainer && !isMember)
                    continue;

                result.Add(new FaceEnrollableUserViewModel
                {
                    UserId = user.Id,
                    FullName = string.IsNullOrWhiteSpace(user.FullName) ? (user.Email ?? user.Id) : user.FullName,
                    Email = user.Email ?? string.Empty,
                    Role = isTrainer ? "Trainer" : "Member",
                    HasFaceProfile = enrolledUserIds.Contains(user.Id)
                });
            }

            return result
                .OrderBy(u => u.HasFaceProfile)
                .ThenBy(u => u.FullName)
                .ToList();
        }

        private async Task<bool> CanUseFaceAsync(string userId)
        {
            var user = await _userManager.FindByIdAsync(userId);
            if (user == null || (user.LockoutEnd.HasValue && user.LockoutEnd > DateTimeOffset.UtcNow))
                return false;
            if (await _userManager.IsInRoleAsync(user, "Trainer")) return true;
            return await _membershipRepository.GetActiveByUserIdAsync(userId) != null;
        }
    }
}
