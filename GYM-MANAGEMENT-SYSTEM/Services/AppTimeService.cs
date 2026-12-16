namespace GYM_MANAGEMENT_SYSTEM.Services;

public sealed class AppTimeService : IAppTimeService
{
    private readonly TimeZoneInfo _timeZone = FindVietnamTimeZone();

    public DateTime UtcNow => DateTime.UtcNow;
    public DateTime LocalNow => TimeZoneInfo.ConvertTimeFromUtc(UtcNow, _timeZone);
    public DateTime Today => LocalNow.Date;

    public DateTime ToLocalTime(DateTime value)
    {
        var utcValue = value.Kind switch
        {
            DateTimeKind.Utc => value,
            DateTimeKind.Local => value.ToUniversalTime(),
            _ => DateTime.SpecifyKind(value, DateTimeKind.Utc)
        };

        return TimeZoneInfo.ConvertTimeFromUtc(utcValue, _timeZone);
    }

    private static TimeZoneInfo FindVietnamTimeZone()
    {
        foreach (var id in new[] { "SE Asia Standard Time", "Asia/Ho_Chi_Minh" })
        {
            try { return TimeZoneInfo.FindSystemTimeZoneById(id); }
            catch (TimeZoneNotFoundException) { }
            catch (InvalidTimeZoneException) { }
        }

        return TimeZoneInfo.CreateCustomTimeZone(
            "Vietnam Standard Time", TimeSpan.FromHours(7),
            "Vietnam Standard Time", "Vietnam Standard Time");
    }
}
