using GYM_MANAGEMENT_SYSTEM.Models;
using GYM_MANAGEMENT_SYSTEM.Repositories;
using GYM_MANAGEMENT_SYSTEM.ViewModels;

namespace GYM_MANAGEMENT_SYSTEM.Services
{
    public class TrainerAttendanceService : ITrainerAttendanceService
    {
        private readonly ITrainerAttendanceRepository _repository;
        private readonly ITrainerService _trainerService;
        private readonly IAppTimeService _timeService;

        public TrainerAttendanceService(
            ITrainerAttendanceRepository repository,
            ITrainerService trainerService,
            IAppTimeService timeService)
        {
            _repository = repository;
            _trainerService = trainerService;
            _timeService = timeService;
        }

        public async Task<TrainerAttendanceStatusViewModel> GetStatusAsync(int trainerId)
        {
            var today = _timeService.Today;
            var todayRecord = await _repository.GetByTrainerAndDateAsync(trainerId, today);

            var history = (await _repository.GetByTrainerAsync(trainerId))
                .Take(14)
                .Select(a => new TrainerAttendanceHistoryItem
                {
                    Date = a.Date,
                    CheckInTime = _timeService.ToLocalTime(a.CheckInTime),
                    Notes = a.Notes
                })
                .ToList();

            return new TrainerAttendanceStatusViewModel
            {
                HasCheckedInToday = todayRecord != null,
                TodayCheckInTime = todayRecord == null
                    ? null
                    : _timeService.ToLocalTime(todayRecord.CheckInTime),
                RecentHistory = history
            };
        }

        public async Task CheckInAsync(int trainerId, string? notes, string method = "Manual")
        {
            var today = _timeService.Today;
            var existing = await _repository.GetByTrainerAndDateAsync(trainerId, today);

            if (existing != null)
            {
                throw new InvalidOperationException("Bạn đã chấm công cho hôm nay rồi.");
            }

            var attendance = new TrainerAttendance
            {
                TrainerId = trainerId,
                Date = today,
                CheckInTime = _timeService.UtcNow,
                Status = "Present",
                Method = method,
                Notes = notes ?? string.Empty
            };

            await _repository.AddAsync(attendance);
        }

        public async Task<AdminAttendanceReportViewModel> GetDailyReportAsync(DateTime date)
        {
            var dateOnly = date.Date;
            var allTrainers = (await _trainerService.GetAllTrainersAsync()).ToList();
            var records = (await _repository.GetByDateAsync(dateOnly)).ToList();

            var rows = allTrainers.Select(t =>
            {
                var record = records.FirstOrDefault(r => r.TrainerId == t.Id);
                return new AdminAttendanceRowViewModel
                {
                    TrainerId = t.Id,
                    TrainerName = t.FullName,
                    HasCheckedIn = record != null,
                    CheckInTime = record == null
                        ? null
                        : _timeService.ToLocalTime(record.CheckInTime),
                    Notes = record?.Notes ?? string.Empty
                };
            })
            .OrderBy(r => r.HasCheckedIn)
            .ThenBy(r => r.TrainerName)
            .ToList();

            return new AdminAttendanceReportViewModel
            {
                Date = dateOnly,
                TotalTrainers = allTrainers.Count,
                PresentCount = rows.Count(r => r.HasCheckedIn),
                AbsentCount = rows.Count(r => !r.HasCheckedIn),
                Rows = rows
            };
        }
    }
}
