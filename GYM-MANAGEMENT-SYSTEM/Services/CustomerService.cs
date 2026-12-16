using GYM_MANAGEMENT_SYSTEM.Models;
using GYM_MANAGEMENT_SYSTEM.Repositories;
using GYM_MANAGEMENT_SYSTEM.ViewModels;
using Microsoft.AspNetCore.Identity;

namespace GYM_MANAGEMENT_SYSTEM.Services;

public sealed class CustomerService : ICustomerService
{
    private readonly ICustomerRepository _customerRepository;
    private readonly IMembershipRepository _membershipRepository;
    private readonly IFaceProfileRepository _faceProfileRepository;
    private readonly IMembershipPackageRepository _packageRepository;
    private readonly IMembershipService _membershipService;
    private readonly IMembershipRenewalService _renewalService;
    private readonly UserManager<ApplicationUser> _userManager;

    public CustomerService(ICustomerRepository customerRepository,
        IMembershipRepository membershipRepository,
        IFaceProfileRepository faceProfileRepository,
        IMembershipPackageRepository packageRepository,
        IMembershipService membershipService,
        IMembershipRenewalService renewalService,
        UserManager<ApplicationUser> userManager)
    {
        _customerRepository = customerRepository;
        _membershipRepository = membershipRepository;
        _faceProfileRepository = faceProfileRepository;
        _packageRepository = packageRepository;
        _membershipService = membershipService;
        _renewalService = renewalService;
        _userManager = userManager;
    }

    public async Task<CustomerManagementViewModel> GetManagementDataAsync()
    {
        var users = await _customerRepository.GetMembersAsync();
        var result = new CustomerManagementViewModel();
        foreach (var user in users)
        {
            var memberships = await _membershipRepository.GetByUserIdAsync(user.Id);
            var latest = memberships.OrderByDescending(x => x.EndDate).FirstOrDefault();
            var effectiveStatus = latest?.Status ?? "None";
            if (effectiveStatus == "Active" && latest!.EndDate < DateTime.UtcNow)
                effectiveStatus = "Expired";

            result.Customers.Add(new CustomerManagementItemViewModel
            {
                UserId = user.Id,
                FullName = string.IsNullOrWhiteSpace(user.FullName) ? user.Email ?? user.Id : user.FullName,
                Email = user.Email ?? string.Empty,
                PhoneNumber = user.PhoneNumber ?? "—",
                CreatedAt = user.CreatedAt,
                MembershipId = latest?.Id,
                MembershipPackage = latest?.MembershipPackage?.Name ?? "Chưa đăng ký",
                MembershipStatus = effectiveStatus,
                MembershipEndDate = latest?.EndDate,
                HasFaceProfile = await _faceProfileRepository.GetByUserIdAsync(user.Id) != null,
                IsLocked = user.LockoutEnd.HasValue && user.LockoutEnd > DateTimeOffset.UtcNow
            });
        }
        return result;
    }

    public async Task<CustomerCreateViewModel> GetCreateModelAsync() => new()
    {
        Packages = (await _packageRepository.GetActivePackagesAsync()).ToList()
    };

    public async Task<(bool Succeeded, IEnumerable<string> Errors)> CreateAsync(CustomerCreateViewModel model)
    {
        var user = new ApplicationUser
        {
            UserName = model.Email,
            Email = model.Email,
            FullName = model.FullName,
            PhoneNumber = model.PhoneNumber,
            EmailConfirmed = true,
            CreatedAt = DateTime.UtcNow
        };
        var result = await _userManager.CreateAsync(user, model.Password);
        if (!result.Succeeded) return (false, result.Errors.Select(x => x.Description));

        await _userManager.AddToRoleAsync(user, "Member");
        if (model.MembershipPackageId.HasValue)
        {
            await _membershipService.RegisterMembershipAsync(new MembershipRegistrationViewModel
            {
                UserId = user.Id,
                MembershipPackageId = model.MembershipPackageId.Value
            });
        }
        return (true, Array.Empty<string>());
    }

    public async Task<CustomerEditViewModel?> GetEditModelAsync(string userId)
    {
        var user = await _userManager.FindByIdAsync(userId);
        if (user == null || !await _userManager.IsInRoleAsync(user, "Member")) return null;
        return new CustomerEditViewModel
        {
            UserId = user.Id,
            FullName = user.FullName,
            Email = user.Email ?? string.Empty,
            PhoneNumber = user.PhoneNumber ?? string.Empty
        };
    }

    public async Task<(bool Succeeded, IEnumerable<string> Errors)> UpdateAsync(CustomerEditViewModel model)
    {
        var user = await _userManager.FindByIdAsync(model.UserId);
        if (user == null || !await _userManager.IsInRoleAsync(user, "Member"))
            return (false, new[] { "Không tìm thấy khách hàng." });

        user.FullName = model.FullName;
        user.Email = model.Email;
        user.UserName = model.Email;
        user.PhoneNumber = model.PhoneNumber;
        var result = await _userManager.UpdateAsync(user);
        return (result.Succeeded, result.Errors.Select(x => x.Description));
    }

    public async Task<bool> DisableAsync(string userId)
    {
        var user = await _userManager.FindByIdAsync(userId);
        if (user == null || !await _userManager.IsInRoleAsync(user, "Member")) return false;

        await _userManager.SetLockoutEnabledAsync(user, true);
        var lockResult = await _userManager.SetLockoutEndDateAsync(user, DateTimeOffset.UtcNow.AddYears(100));
        if (!lockResult.Succeeded) return false;

        var memberships = await _membershipRepository.GetByUserIdAsync(userId);
        foreach (var membership in memberships.Where(x => x.Status == "Active"))
            await _membershipService.CancelMembershipAsync(membership.Id);

        await _faceProfileRepository.DeleteByUserIdAsync(userId);
        await _userManager.UpdateSecurityStampAsync(user);
        return true;
    }

    public async Task<bool> RenewAsync(int membershipId)
    {
        var membership = await _membershipRepository.GetByIdAsync(membershipId);
        if (membership == null || membership.EndDate >= DateTime.UtcNow) return false;
        if (membership.Status == "Active")
        {
            membership.Status = "Expired";
            await _membershipRepository.UpdateAsync(membership);
        }
        await _renewalService.RenewMembershipAsync(membershipId);
        return true;
    }

    public async Task<bool> CancelAsync(int membershipId)
    {
        var membership = await _membershipRepository.GetByIdAsync(membershipId);
        if (membership == null || membership.Status != "Active") return false;
        var cancelled = await _membershipService.CancelMembershipAsync(membershipId);
        if (cancelled) await _faceProfileRepository.DeleteByUserIdAsync(membership.UserId);
        return cancelled;
    }
}
