using System.Net;
using System.Security.Cryptography;
using System.Text;

namespace GYM_MANAGEMENT_SYSTEM.VNPay;

public class VNPayRequest
{
    private readonly SortedList<string, string> _parameters = new();
    private readonly VNPayConfig _config;

    public VNPayRequest(VNPayConfig config)
    {
        _config = config;
    }

    public void AddParameter(string key, string value)
    {
        if (!string.IsNullOrEmpty(value))
            _parameters[key] = value;
    }

    public string CreatePaymentUrl(string ipAddress)
    {
        ValidateConfiguration();

        AddParameter("vnp_Version", _config.Version);
        AddParameter("vnp_Command", _config.Command);
        AddParameter("vnp_TmnCode", _config.TmnCode);
        AddParameter("vnp_CurrCode", _config.CurrCode);
        AddParameter("vnp_Locale", _config.Locale);
        AddParameter("vnp_ReturnUrl", _config.ReturnUrl);
        AddParameter("vnp_IpAddr", ipAddress);
        AddParameter("vnp_CreateDate", DateTime.Now.ToString("yyyyMMddHHmmss"));
        AddParameter("vnp_ExpireDate", DateTime.Now.AddMinutes(15).ToString("yyyyMMddHHmmss"));

        var queryString = GetQueryString();
        return $"{_config.BaseUrl}?{queryString}&vnp_SecureHash={GetSecureHash()}";
    }

    public string GetQueryString() => string.Join("&", _parameters.Select(param =>
        $"{WebUtility.UrlEncode(param.Key)}={WebUtility.UrlEncode(param.Value)}"));

    public string GetSecureHash()
    {
        using var hmac = new HMACSHA512(Encoding.UTF8.GetBytes(_config.HashSecret));
        return Convert.ToHexString(
            hmac.ComputeHash(Encoding.UTF8.GetBytes(GetQueryString()))).ToLowerInvariant();
    }

    public bool ValidateSignature(string inputHash, string secureHash)
    {
        if (string.IsNullOrWhiteSpace(inputHash) || string.IsNullOrWhiteSpace(secureHash))
            return false;

        try
        {
            return CryptographicOperations.FixedTimeEquals(
                Convert.FromHexString(inputHash), Convert.FromHexString(secureHash));
        }
        catch (FormatException)
        {
            return false;
        }
    }

    public Dictionary<string, string> ParseResponse(string queryString)
    {
        var result = new Dictionary<string, string>();
        foreach (var param in queryString.TrimStart('?').Split('&', StringSplitOptions.RemoveEmptyEntries))
        {
            var parts = param.Split('=', 2);
            if (parts.Length == 2)
                result[WebUtility.UrlDecode(parts[0])] = WebUtility.UrlDecode(parts[1]);
        }
        return result;
    }

    public bool VerifySignature(string queryString, string hashSecret) =>
        VerifySignature(ParseResponse(queryString), hashSecret);

    public bool VerifySignature(IReadOnlyDictionary<string, string> values, string hashSecret)
    {
        if (!values.TryGetValue("vnp_SecureHash", out var receivedHash))
            return false;

        var signedValues = new SortedList<string, string>();
        foreach (var item in values)
        {
            if (!item.Key.StartsWith("vnp_") ||
                item.Key.Equals("vnp_SecureHash", StringComparison.OrdinalIgnoreCase) ||
                item.Key.Equals("vnp_SecureHashType", StringComparison.OrdinalIgnoreCase) ||
                string.IsNullOrEmpty(item.Value))
                continue;

            signedValues[item.Key] = item.Value;
        }

        var data = string.Join("&", signedValues.Select(item =>
            $"{WebUtility.UrlEncode(item.Key)}={WebUtility.UrlEncode(item.Value)}"));
        using var hmac = new HMACSHA512(Encoding.UTF8.GetBytes(hashSecret));
        var expectedHash = Convert.ToHexString(
            hmac.ComputeHash(Encoding.UTF8.GetBytes(data))).ToLowerInvariant();
        return ValidateSignature(receivedHash, expectedHash);
    }

    private void ValidateConfiguration()
    {
        if (string.IsNullOrWhiteSpace(_config.TmnCode) ||
            string.IsNullOrWhiteSpace(_config.HashSecret))
        {
            throw new InvalidOperationException(
                "VNPay chưa được cấu hình. Vui lòng thiết lập TmnCode và HashSecret của merchant sandbox.");
        }

        if (string.IsNullOrWhiteSpace(_config.BaseUrl) ||
            string.IsNullOrWhiteSpace(_config.ReturnUrl))
            throw new InvalidOperationException("VNPay thiếu BaseUrl hoặc ReturnUrl.");
    }
}
