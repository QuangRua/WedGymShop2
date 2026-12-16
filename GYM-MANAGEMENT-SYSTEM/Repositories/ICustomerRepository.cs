using GYM_MANAGEMENT_SYSTEM.Models;

namespace GYM_MANAGEMENT_SYSTEM.Repositories;

public interface ICustomerRepository
{
    Task<IReadOnlyList<ApplicationUser>> GetMembersAsync();
}
