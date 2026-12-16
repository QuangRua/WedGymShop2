using GYM_MANAGEMENT_SYSTEM.Services;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace GYM_MANAGEMENT_SYSTEM.Controllers
{
    [Authorize(Roles = "Admin")]
    public class AttendanceController : Controller
    {
        private readonly ITrainerAttendanceService _attendanceService;
        private readonly IAppTimeService _timeService;

        public AttendanceController(
            ITrainerAttendanceService attendanceService,
            IAppTimeService timeService)
        {
            _attendanceService = attendanceService;
            _timeService = timeService;
        }

        // GET: /Attendance?date=2026-07-20
        public async Task<IActionResult> Index(DateTime? date)
        {
            var target = date ?? _timeService.Today;
            var report = await _attendanceService.GetDailyReportAsync(target);
            return View(report);
        }
    }
}
