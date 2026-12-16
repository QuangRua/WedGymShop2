namespace GYM_MANAGEMENT_SYSTEM.Services;

public interface IAppTimeService
{
    DateTime UtcNow { get; }
    DateTime LocalNow { get; }
    DateTime Today { get; }
    DateTime ToLocalTime(DateTime value);
}
