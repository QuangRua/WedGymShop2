using Microsoft.AspNetCore.DataProtection;
using QRCoder;

namespace GYM_MANAGEMENT_SYSTEM.Services;

public interface IMockPaymentLinkService
{
    string CreateToken(int paymentId);
    bool TryReadToken(string token, out int paymentId);
    string CreateQrDataUri(string url);
}

public sealed class MockPaymentLinkService : IMockPaymentLinkService
{
    private readonly ITimeLimitedDataProtector _protector;

    public MockPaymentLinkService(IDataProtectionProvider provider)
    {
        _protector = provider
            .CreateProtector("IronFit.MockPayment.Confirmation.v1")
            .ToTimeLimitedDataProtector();
    }

    public string CreateToken(int paymentId) =>
        _protector.Protect(paymentId.ToString(), TimeSpan.FromMinutes(15));

    public bool TryReadToken(string token, out int paymentId)
    {
        paymentId = 0;
        try
        {
            return int.TryParse(_protector.Unprotect(token), out paymentId);
        }
        catch (Exception ex) when (ex is System.Security.Cryptography.CryptographicException or FormatException)
        {
            return false;
        }
    }

    public string CreateQrDataUri(string url)
    {
        using var generator = new QRCodeGenerator();
        using var data = generator.CreateQrCode(url, QRCodeGenerator.ECCLevel.Q);
        var qrCode = new PngByteQRCode(data);
        return $"data:image/png;base64,{Convert.ToBase64String(qrCode.GetGraphic(12))}";
    }
}
