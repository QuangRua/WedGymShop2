using System.ComponentModel.DataAnnotations;
using GYM_MANAGEMENT_SYSTEM.Models;

namespace GYM_MANAGEMENT_SYSTEM.ViewModels;

public class CustomerManagementViewModel
{
    public List<CustomerManagementItemViewModel> Customers { get; set; } = new();
    public int TotalCustomers => Customers.Count;
    public int ActiveMemberships => Customers.Count(x => x.MembershipStatus == "Active");
    public int FaceProfiles => Customers.Count(x => x.HasFaceProfile);
}

public class CustomerManagementItemViewModel
{
    public string UserId { get; set; } = string.Empty;
    public string FullName { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;
    public string PhoneNumber { get; set; } = string.Empty;
    public DateTime CreatedAt { get; set; }
    public int? MembershipId { get; set; }
    public string MembershipPackage { get; set; } = "Chưa đăng ký";
    public string MembershipStatus { get; set; } = "None";
    public DateTime? MembershipEndDate { get; set; }
    public bool HasFaceProfile { get; set; }
    public bool IsLocked { get; set; }
}

public class CustomerCreateViewModel
{
    [Required, StringLength(100, MinimumLength = 2)]
    public string FullName { get; set; } = string.Empty;
    [Required, EmailAddress]
    public string Email { get; set; } = string.Empty;
    [Required, Phone]
    public string PhoneNumber { get; set; } = string.Empty;
    [Required, StringLength(100, MinimumLength = 6), DataType(DataType.Password)]
    public string Password { get; set; } = string.Empty;
    public int? MembershipPackageId { get; set; }
    public IReadOnlyList<MembershipPackage> Packages { get; set; } = Array.Empty<MembershipPackage>();
}

public class CustomerEditViewModel
{
    [Required]
    public string UserId { get; set; } = string.Empty;
    [Required, StringLength(100, MinimumLength = 2)]
    public string FullName { get; set; } = string.Empty;
    [Required, EmailAddress]
    public string Email { get; set; } = string.Empty;
    [Required, Phone]
    public string PhoneNumber { get; set; } = string.Empty;
}
