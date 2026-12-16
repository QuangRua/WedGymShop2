using GYM_MANAGEMENT_SYSTEM.ViewModels;

namespace GYM_MANAGEMENT_SYSTEM.Services;

public interface ICustomerService
{
    Task<CustomerManagementViewModel> GetManagementDataAsync();
    Task<CustomerCreateViewModel> GetCreateModelAsync();
    Task<(bool Succeeded, IEnumerable<string> Errors)> CreateAsync(CustomerCreateViewModel model);
    Task<CustomerEditViewModel?> GetEditModelAsync(string userId);
    Task<(bool Succeeded, IEnumerable<string> Errors)> UpdateAsync(CustomerEditViewModel model);
    Task<bool> DisableAsync(string userId);
    Task<bool> RenewAsync(int membershipId);
    Task<bool> CancelAsync(int membershipId);
}
