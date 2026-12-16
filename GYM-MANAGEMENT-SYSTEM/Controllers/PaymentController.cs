using GYM_MANAGEMENT_SYSTEM.Models;
using GYM_MANAGEMENT_SYSTEM.Services;
using GYM_MANAGEMENT_SYSTEM.ViewModels;
using GYM_MANAGEMENT_SYSTEM.VNPay;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Options;
using System.Net;

namespace GYM_MANAGEMENT_SYSTEM.Controllers
{
    [Authorize]
    public class PaymentController : Controller
    {
        private readonly IPaymentService _paymentService;
        private readonly IMembershipService _membershipService;
        private readonly VNPayConfig _vnpayConfig;
        private readonly IMockPaymentLinkService? _mockPaymentLinkService;
        private readonly IAppTimeService _timeService;

        public PaymentController(
            IPaymentService paymentService,
            IMembershipService membershipService,
            IOptions<VNPayConfig> vnpayConfig,
            IMockPaymentLinkService? mockPaymentLinkService = null,
            IAppTimeService? timeService = null)
        {
            _paymentService = paymentService;
            _membershipService = membershipService;
            _vnpayConfig = vnpayConfig.Value;
            _mockPaymentLinkService = mockPaymentLinkService;
            _timeService = timeService ?? new AppTimeService();
        }

        // GET: /Payment
        public async Task<IActionResult> Index()
        {
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value
                         ?? User.Identity?.Name;

            if (string.IsNullOrEmpty(userId))
            {
                return RedirectToAction("Login", "Account");
            }

            var payments = await _paymentService.GetUserPaymentsAsync(userId);
            var viewModels = payments.Select(p => new PaymentIndexViewModel
            {
                Id = p.Id,
                UserId = p.UserId,
                MembershipId = p.MembershipId,
                Amount = p.Amount,
                Method = p.Method,
                Status = p.Status,
                TransactionId = p.TransactionId,
                PaymentInfo = p.PaymentInfo,
                CreatedAt = p.CreatedAt
            }).ToList();

            return View(viewModels);
        }

        // GET: /Payment/Create
        public async Task<IActionResult> Create(int membershipId)
        {
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value
                         ?? User.Identity?.Name;

            if (string.IsNullOrEmpty(userId))
            {
                return RedirectToAction("Login", "Account");
            }

            var membership = await _membershipService.GetByIdAsync(membershipId);
            if (membership == null)
            {
                TempData["ErrorMessage"] = "Không tìm thấy gói tập.";
                return RedirectToAction("Index", "Membership");
            }

            var viewModel = new PaymentCreateViewModel
            {
                UserId = userId,
                MembershipId = membershipId,
                Amount = membership.MembershipPackage?.Price ?? 0,
                Method = "VNPay",
                PaymentInfo = $"Thanh toán gói tập #{membershipId}"
            };

            return View(viewModel);
        }

        // POST: /Payment/Create
        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> Create(PaymentCreateViewModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            try
            {
                // Lưu payment
                // Payment được tạo trong CreateVNPayPaymentUrl để tránh ghi trùng giao dịch.

                // Chuyển sang VNPay
                var ipAddress = GetIpAddress();
                var paymentUrl = await _paymentService.CreateVNPayPaymentUrl(model.MembershipId, ipAddress);

                return Redirect(paymentUrl);
            }
            catch (Exception ex)
            {
                ModelState.AddModelError("", ex.Message);
                return View(model);
            }
        }

        // GET: /Payment/VNPayReturn
        public async Task<IActionResult> VNPayReturn()
        {
            var queryString = Request.QueryString.ToString();
            var response = new Dictionary<string, string>();


            if (!string.IsNullOrEmpty(queryString))
            {
                var query = queryString.TrimStart('?').Split('&');
                foreach (var param in query)
                {
                    var parts = param.Split('=');
                    if (parts.Length == 2)
                    {
                        response[parts[0]] = WebUtility.UrlDecode(parts[1]);
                    }
                }
            }


            var result = await _paymentService.ProcessVNPayReturn(response);

            if (result)
            {
                TempData["SuccessMessage"] = "Thanh toán thành công!";
            }
            else
            {
                TempData["ErrorMessage"] = "Thanh toán thất bại. Vui lòng thử lại.";
            }

            return RedirectToAction(nameof(Index));
        }

        [HttpGet]
        public async Task<IActionResult> MockCheckout(int paymentId)
        {
            if (!_vnpayConfig.UseMock) return NotFound();

            var payment = await _paymentService.GetPaymentByIdAsync(paymentId);
            if (payment == null || payment.Status != "Pending") return NotFound();
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value;
            if (payment.UserId != userId) return Forbid();
            if (_mockPaymentLinkService == null) return StatusCode(500);

            var token = _mockPaymentLinkService.CreateToken(payment.Id);
            var confirmPath = Url.Action(nameof(MockConfirm), "Payment", new { token })!;
            var baseUrl = string.IsNullOrWhiteSpace(_vnpayConfig.MockPublicBaseUrl)
                ? $"{Request.Scheme}://{Request.Host}"
                : _vnpayConfig.MockPublicBaseUrl.TrimEnd('/');
            var confirmationUrl = $"{baseUrl}{confirmPath}";

            return View(new MockPaymentCheckoutViewModel
            {
                Payment = payment,
                ConfirmationUrl = confirmationUrl,
                QrDataUri = _mockPaymentLinkService.CreateQrDataUri(confirmationUrl)
            });
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> MockCheckout(int paymentId, bool succeeded)
        {
            if (!_vnpayConfig.UseMock) return NotFound();

            var payment = await _paymentService.GetPaymentByIdAsync(paymentId);
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value;
            if (payment == null || payment.UserId != userId) return Forbid();

            var result = await _paymentService.ProcessMockPaymentAsync(paymentId, succeeded);
            TempData[result ? "SuccessMessage" : "ErrorMessage"] = result
                ? "Thanh toán giả lập thành công."
                : "Thanh toán giả lập thất bại.";
            return RedirectToAction(nameof(Index));
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> MockCancel(int paymentId)
        {
            if (!_vnpayConfig.UseMock) return NotFound();

            var payment = await _paymentService.GetPaymentByIdAsync(paymentId);
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value;
            if (payment == null || payment.UserId != userId) return Forbid();

            var cancelled = await _paymentService.CancelPendingPaymentAsync(paymentId);
            TempData[cancelled ? "SuccessMessage" : "ErrorMessage"] = cancelled
                ? "Đã hủy giao dịch QR. Mã QR không còn hiệu lực."
                : "Giao dịch đã được xử lý, không thể hủy.";
            return RedirectToAction(nameof(Index));
        }

        [HttpGet]
        [AllowAnonymous]
        public async Task<IActionResult> MockConfirm(string token)
        {
            if (!_vnpayConfig.UseMock || _mockPaymentLinkService == null ||
                !_mockPaymentLinkService.TryReadToken(token, out var paymentId))
                return BadRequest("Liên kết xác nhận không hợp lệ hoặc đã hết hạn.");

            var payment = await _paymentService.GetPaymentByIdAsync(paymentId);
            if (payment == null) return NotFound();
            return View(new MockPaymentConfirmViewModel { Payment = payment, Token = token });
        }

        [HttpPost]
        [AllowAnonymous]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> MockConfirm(string token, bool succeeded)
        {
            if (!_vnpayConfig.UseMock || _mockPaymentLinkService == null ||
                !_mockPaymentLinkService.TryReadToken(token, out var paymentId))
                return BadRequest("Liên kết xác nhận không hợp lệ hoặc đã hết hạn.");

            var result = await _paymentService.ProcessMockPaymentAsync(paymentId, succeeded);
            var payment = await _paymentService.GetPaymentByIdAsync(paymentId);
            if (payment == null) return NotFound();
            // Giao dịch đã bị hủy: không hiện "xác nhận", để view báo giao dịch đã xử lý.
            ViewBag.Succeeded = result;
            ViewBag.Completed = payment.Status != "Cancelled";
            return View(new MockPaymentConfirmViewModel { Payment = payment, Token = token });
        }

        [HttpGet]
        public async Task<IActionResult> MockStatus(int paymentId)
        {
            if (!_vnpayConfig.UseMock) return NotFound();
            var payment = await _paymentService.GetPaymentByIdAsync(paymentId);
            if (payment == null) return NotFound();
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value;
            if (payment.UserId != userId) return Forbid();

            return Json(new { payment.Status, payment.TransactionId });
        }

        // GET: /Payment/Details/5
        public async Task<IActionResult> Details(int id)
        {
            var payment = await _paymentService.GetPaymentByIdAsync(id);
            if (payment == null)
            {
                return NotFound();
            }

            var viewModel = new PaymentIndexViewModel
            {
                Id = payment.Id,
                UserId = payment.UserId,
                MembershipId = payment.MembershipId,
                Amount = payment.Amount,
                Method = payment.Method,
                Status = payment.Status,
                TransactionId = payment.TransactionId,
                PaymentInfo = payment.PaymentInfo,
                CreatedAt = payment.CreatedAt
            };

            return View(viewModel);
        }

        private string GetIpAddress()
        {
            var ipAddress = Request.Headers["X-Forwarded-For"].FirstOrDefault();
            if (string.IsNullOrEmpty(ipAddress))
            {
                ipAddress = HttpContext.Connection.RemoteIpAddress?.ToString();
            }
            return ipAddress ?? "127.0.0.1";
        }

        // GET: /Payment/History
        // NOTE: đây trước đây có 2 action cùng tên "History" (1 bản không tham số,
        // 1 bản nhận PaymentHistoryFilterViewModel) gây lỗi AmbiguousMatchException.
        // Đã xóa bản không tham số vì bản này (có filter + thống kê) bao gồm đầy đủ
        // chức năng của bản kia — khi gọi /Payment/History không kèm query string,
        // toàn bộ điều kiện if bên dưới đều false nên sẽ tự rơi vào nhánh
        // GetPaymentHistoryAsync(userId), hành vi giống hệt bản cũ.
        public async Task<IActionResult> History(PaymentHistoryFilterViewModel filter)
        {
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value
                         ?? User.Identity?.Name;

            if (string.IsNullOrEmpty(userId))
            {
                return RedirectToAction("Login", "Account");
            }


            var isAdmin = User.IsInRole("Admin");
            IEnumerable<Payment> payments;

            if (isAdmin)
            {
                payments = await _paymentService.SearchAllPaymentsAsync(
                    filter.SearchTerm,
                    NormalizeStatus(filter.Status),
                    filter.FromDate,
                    filter.ToDate);
            }
            else if (NormalizeStatus(filter.Status) is { } selectedStatus)
            {
                payments = await _paymentService.GetPaymentHistoryByStatusAsync(userId, selectedStatus);
            }
            else if (!string.IsNullOrEmpty(filter.SearchTerm) || filter.FromDate.HasValue || filter.ToDate.HasValue)
            {
                payments = await _paymentService.SearchPaymentsAsync(userId, filter.SearchTerm, filter.FromDate, filter.ToDate);
            }
            else
            {
                payments = await _paymentService.GetPaymentHistoryAsync(userId);
            }

            var viewModels = payments.Select(p => new PaymentIndexViewModel
            {
                Id = p.Id,
                UserId = p.UserId,
                MembershipId = p.MembershipId,
                Amount = p.Amount,
                Method = p.Method,
                Status = p.Status,
                TransactionId = p.TransactionId,
                PaymentInfo = p.PaymentInfo,
                CreatedAt = _timeService.ToLocalTime(p.CreatedAt)
            }).ToList();

            var stats = isAdmin
                ? await _paymentService.GetAllPaymentStatisticsAsync()
                : await _paymentService.GetPaymentStatisticsAsync(userId);
            ViewBag.Statistics = stats;
            ViewBag.IsAdminHistory = isAdmin;

            return View(viewModels);
        }

        private static string? NormalizeStatus(string? status)
        {
            if (string.IsNullOrWhiteSpace(status) ||
                status.Equals("Tất cả", StringComparison.OrdinalIgnoreCase))
                return null;

            return status;
        }

        // GET: /Payment/Statistics
        public async Task<IActionResult> Statistics()
        {
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value
                         ?? User.Identity?.Name;

            if (string.IsNullOrEmpty(userId))
            {
                return RedirectToAction("Login", "Account");
            }

            var stats = User.IsInRole("Admin")
                ? await _paymentService.GetAllPaymentStatisticsAsync()
                : await _paymentService.GetPaymentStatisticsAsync(userId);
            return View(stats);
        }

        // GET: /Payment/ExportCSV
        public async Task<IActionResult> ExportCSV(DateTime? fromDate = null, DateTime? toDate = null)
        {
            var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value
                         ?? User.Identity?.Name;

            if (string.IsNullOrEmpty(userId))
            {
                return RedirectToAction("Login", "Account");
            }

            var payments = User.IsInRole("Admin")
                ? await _paymentService.GetAllPaymentHistoryAsync(fromDate, toDate)
                : await _paymentService.GetPaymentHistoryAsync(userId, fromDate, toDate);

            var csv = new System.Text.StringBuilder();
            csv.AppendLine("Mã GD,Số tiền,Phương thức,Trạng thái,Mã GD VNPay,Ngày,Thông tin");

            foreach (var p in payments)
            {
                var localCreatedAt = _timeService.ToLocalTime(p.CreatedAt);
                csv.AppendLine($"{p.Id},{p.Amount:N0},{p.Method},{p.Status},{p.TransactionId},{localCreatedAt:dd/MM/yyyy HH:mm},{p.PaymentInfo}");
            }

            var bytes = System.Text.Encoding.UTF8.GetBytes(csv.ToString());
            return File(bytes, "text/csv", $"payment_history_{DateTime.Now:yyyyMMdd}.csv");
        }
    }
}
