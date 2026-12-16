using GYM_MANAGEMENT_SYSTEM.Models;

namespace GYM_MANAGEMENT_SYSTEM.ViewModels;

public class MockPaymentCheckoutViewModel
{
    public Payment Payment { get; set; } = null!;
    public string QrDataUri { get; set; } = string.Empty;
    public string ConfirmationUrl { get; set; } = string.Empty;
}

public class MockPaymentConfirmViewModel
{
    public Payment Payment { get; set; } = null!;
    public string Token { get; set; } = string.Empty;
}
