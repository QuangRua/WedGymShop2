using GYM_MANAGEMENT_SYSTEM.Models;
using GYM_MANAGEMENT_SYSTEM.Repositories;
using GYM_MANAGEMENT_SYSTEM.ViewModels;
using GYM_MANAGEMENT_SYSTEM.VNPay;
using Microsoft.Extensions.Options;

namespace GYM_MANAGEMENT_SYSTEM.Services
{
    public class PaymentService : IPaymentService
    {
        private readonly IPaymentRepository _paymentRepository;
        private readonly IMembershipRepository _membershipRepository;
        private readonly IMembershipPackageRepository _packageRepository;
        private readonly VNPayConfig _vnpayConfig;

        public PaymentService(
            IPaymentRepository paymentRepository,
            IMembershipRepository membershipRepository,
            IMembershipPackageRepository packageRepository,
            IOptions<VNPayConfig> vnpayConfig)
        {
            _paymentRepository = paymentRepository;
            _membershipRepository = membershipRepository;
            _packageRepository = packageRepository;
            _vnpayConfig = vnpayConfig.Value;
        }

        public async Task<Payment> CreatePaymentAsync(PaymentCreateViewModel model)
        {
            var membership = await _membershipRepository.GetByIdAsync(model.MembershipId);
            if (membership == null)
            {
                throw new KeyNotFoundException("Không tìm thấy gói tập.");
            }

            var payment = new Payment
            {
                UserId = model.UserId,
                MembershipId = model.MembershipId,
                Amount = model.Amount,
                Method = model.Method,
                Status = "Pending",
                TransactionId = "",
                PaymentInfo = model.PaymentInfo,
                CreatedAt = DateTime.UtcNow
            };

            return await _paymentRepository.AddAsync(payment);
        }

        public async Task<Payment?> GetPaymentByIdAsync(int id)
        {
            return await _paymentRepository.GetByIdAsync(id);
        }

        public async Task<IEnumerable<Payment>> GetUserPaymentsAsync(string userId)
        {
            return await _paymentRepository.GetByUserIdAsync(userId);
        }

        public async Task<Payment> UpdatePaymentStatusAsync(int id, string status, string transactionId = "")
        {
            var payment = await _paymentRepository.GetByIdAsync(id);
            if (payment == null)
            {
                throw new KeyNotFoundException("Không tìm thấy thanh toán.");
            }

            payment.Status = status;
            if (!string.IsNullOrEmpty(transactionId))
            {
                payment.TransactionId = transactionId;
            }

            return await _paymentRepository.UpdateAsync(payment);
        }

        public async Task<bool> ProcessVNPayReturn(Dictionary<string, string> response)
        {
            var vnpay = new VNPayRequest(_vnpayConfig);
            if (!vnpay.VerifySignature(response, _vnpayConfig.HashSecret))
                return false;

            response.TryGetValue("vnp_TransactionNo", out var transactionId);
            response.TryGetValue("vnp_ResponseCode", out var responseCode);
            response.TryGetValue("vnp_TransactionStatus", out var transactionStatus);
            response.TryGetValue("vnp_TxnRef", out var txnRef);
            response.TryGetValue("vnp_Amount", out var amountText);
            response.TryGetValue("vnp_PayDate", out var payDate);

            if (!int.TryParse(txnRef, out var paymentId))
                return false;

            var payment = await _paymentRepository.GetByIdAsync(paymentId);
            if (payment == null || payment.Status != "Pending")
                return false;

            if (!long.TryParse(amountText, out var paidAmount) ||
                paidAmount != (long)(payment.Amount * 100))
                return false;

            if (responseCode == "00" &&
                (string.IsNullOrEmpty(transactionStatus) || transactionStatus == "00"))
            {
                payment.Status = "Success";
                payment.TransactionId = transactionId ?? string.Empty;
                payment.PaymentInfo = $"VNPay - {payDate}";
                await _paymentRepository.UpdateAsync(payment);

                var membership = payment.MembershipId.HasValue
                    ? await _membershipRepository.GetByIdAsync(payment.MembershipId.Value)
                    : null;
                if (membership != null)
                {
                    membership.Status = "Active";
                    await _membershipRepository.UpdateAsync(membership);
                }

                return true;
            }

            payment.Status = "Failed";
            payment.PaymentInfo = $"VNPay Error: {responseCode}";
            await _paymentRepository.UpdateAsync(payment);
            return false;
        }

        public async Task<string> CreateVNPayPaymentUrl(int membershipId, string ipAddress)
        {
            if (!_vnpayConfig.UseMock &&
                (string.IsNullOrWhiteSpace(_vnpayConfig.TmnCode) ||
                string.IsNullOrWhiteSpace(_vnpayConfig.HashSecret)))
            {
                throw new InvalidOperationException(
                    "VNPay chưa được cấu hình. Vui lòng thêm TmnCode và HashSecret sandbox.");
            }

            var membership = await _membershipRepository.GetByIdAsync(membershipId);
            if (membership == null)
            {
                throw new KeyNotFoundException("Không tìm thấy gói tập.");
            }

            var package = await _packageRepository.GetByIdAsync(membership.MembershipPackageId);
            if (package == null)
            {
                throw new KeyNotFoundException("Không tìm thấy gói tập.");
            }
         var payment = await CreatePaymentAsync(new PaymentCreateViewModel
            {
                UserId = membership.UserId,
                MembershipId = membershipId,
                Amount = package.Price,
                Method = "VNPay",
                PaymentInfo = $"Thanh toán gói {package.Name} - {membershipId}"
            });

            if (_vnpayConfig.UseMock)
                return $"/Payment/MockCheckout?paymentId={payment.Id}";

        
            var vnpay = new VNPayRequest(_vnpayConfig);
            vnpay.AddParameter("vnp_Amount", (package.Price * 100).ToString());
            vnpay.AddParameter("vnp_OrderInfo", $"Thanh toan goi tap ma {membershipId}");
            vnpay.AddParameter("vnp_OrderType", "other");
            vnpay.AddParameter("vnp_TxnRef", payment.Id.ToString());

            return vnpay.CreatePaymentUrl(ipAddress);
        }

        public async Task<bool> ProcessMockPaymentAsync(int paymentId, bool succeeded)
        {
            if (!_vnpayConfig.UseMock)
                throw new InvalidOperationException("Cổng thanh toán giả lập chỉ dùng trong môi trường Development.");

            var payment = await _paymentRepository.GetByIdAsync(paymentId);
            if (payment == null || payment.Status != "Pending")
                return false;

            payment.Status = succeeded ? "Success" : "Failed";
            payment.TransactionId = $"MOCK-{payment.Id}-{DateTime.UtcNow:yyyyMMddHHmmss}";
            payment.PaymentInfo = succeeded
                ? "VNPay Mock Sandbox - Thanh toán giả lập thành công"
                : "VNPay Mock Sandbox - Thanh toán giả lập thất bại";
            await _paymentRepository.UpdateAsync(payment);

            if (succeeded && payment.MembershipId.HasValue)
            {
                var membership = await _membershipRepository.GetByIdAsync(payment.MembershipId.Value);
                if (membership != null)
                {
                    membership.Status = "Active";
                    await _membershipRepository.UpdateAsync(membership);
                }
            }

            return succeeded;
        }

        // Hủy giao dịch đang chờ: đổi trạng thái sang Cancelled nên QR/token cũ không còn dùng được
        // (ProcessMockPaymentAsync chỉ xử lý giao dịch Pending).
        public async Task<bool> CancelPendingPaymentAsync(int paymentId)
        {
            var payment = await _paymentRepository.GetByIdAsync(paymentId);
            if (payment == null || payment.Status != "Pending")
                return false;

            payment.Status = "Cancelled";
            payment.PaymentInfo = "Giao dịch QR đã bị hủy - mã QR hết hiệu lực";
            await _paymentRepository.UpdateAsync(payment);
            return true;
        }

        public async Task<IEnumerable<Payment>> GetPaymentsByMembershipAsync(int membershipId)
        {
            return await _paymentRepository.GetByMembershipIdAsync(membershipId);
        }

        public async Task<IEnumerable<Payment>> GetPaymentHistoryAsync(string userId, DateTime? fromDate = null, DateTime? toDate = null)
        {
            var payments = await _paymentRepository.GetByUserIdAsync(userId);

            if (fromDate.HasValue)
            {
                payments = payments.Where(p => p.CreatedAt >= fromDate.Value);
            }

            if (toDate.HasValue)
            {
                payments = payments.Where(p => p.CreatedAt <= toDate.Value);
            }

            return payments.OrderByDescending(p => p.CreatedAt);
        }

        public async Task<IEnumerable<Payment>> GetPaymentHistoryByStatusAsync(string userId, string status)
        {
            var payments = await _paymentRepository.GetByUserIdAsync(userId);
            return payments.Where(p => p.Status == status)
                           .OrderByDescending(p => p.CreatedAt);
        }

        public async Task<IEnumerable<Payment>> SearchPaymentsAsync(string userId, string? searchTerm = null, DateTime? fromDate = null, DateTime? toDate = null)
        {
            var payments = await _paymentRepository.GetByUserIdAsync(userId);

            if (!string.IsNullOrEmpty(searchTerm))
            {
                payments = payments.Where(p =>
                    p.TransactionId.Contains(searchTerm, StringComparison.OrdinalIgnoreCase) ||
                    p.PaymentInfo.Contains(searchTerm, StringComparison.OrdinalIgnoreCase) ||
                    p.Method.Contains(searchTerm, StringComparison.OrdinalIgnoreCase)
                );
            }

            if (fromDate.HasValue)
            {
                payments = payments.Where(p => p.CreatedAt >= fromDate.Value);
            }

            if (toDate.HasValue)
            {
                payments = payments.Where(p => p.CreatedAt <= toDate.Value);
            }

            return payments.OrderByDescending(p => p.CreatedAt);
        }

        public async Task<PaymentStatisticsViewModel> GetPaymentStatisticsAsync(string userId)
        {
            var payments = await _paymentRepository.GetByUserIdAsync(userId);

            return BuildStatistics(payments);
        }

        public async Task<IEnumerable<Payment>> GetAllPaymentHistoryAsync(
            DateTime? fromDate = null,
            DateTime? toDate = null)
        {
            var payments = await _paymentRepository.GetAllAsync();
            return ApplyFilters(payments, null, null, fromDate, toDate);
        }

        public async Task<IEnumerable<Payment>> SearchAllPaymentsAsync(
            string? searchTerm = null,
            string? status = null,
            DateTime? fromDate = null,
            DateTime? toDate = null)
        {
            var payments = await _paymentRepository.GetAllAsync();
            return ApplyFilters(payments, searchTerm, status, fromDate, toDate);
        }

        public async Task<PaymentStatisticsViewModel> GetAllPaymentStatisticsAsync()
        {
            var payments = await _paymentRepository.GetAllAsync();
            return BuildStatistics(payments);
        }

        private static IEnumerable<Payment> ApplyFilters(
            IEnumerable<Payment> payments,
            string? searchTerm,
            string? status,
            DateTime? fromDate,
            DateTime? toDate)
        {
            if (!string.IsNullOrWhiteSpace(status))
                payments = payments.Where(p => p.Status == status);

            if (!string.IsNullOrWhiteSpace(searchTerm))
            {
                payments = payments.Where(p =>
                    p.TransactionId.Contains(searchTerm, StringComparison.OrdinalIgnoreCase) ||
                    p.PaymentInfo.Contains(searchTerm, StringComparison.OrdinalIgnoreCase) ||
                    p.Method.Contains(searchTerm, StringComparison.OrdinalIgnoreCase) ||
                    p.UserId.Contains(searchTerm, StringComparison.OrdinalIgnoreCase));
            }

            if (fromDate.HasValue)
                payments = payments.Where(p => p.CreatedAt >= fromDate.Value.Date);

            if (toDate.HasValue)
            {
                var exclusiveEnd = toDate.Value.Date.AddDays(1);
                payments = payments.Where(p => p.CreatedAt < exclusiveEnd);
            }

            return payments.OrderByDescending(p => p.CreatedAt);
        }

        private static PaymentStatisticsViewModel BuildStatistics(IEnumerable<Payment> source)
        {
            var payments = source.ToList();

            var stats = new PaymentStatisticsViewModel
            {
                TotalPayments = payments.Count(),
                TotalAmount = payments.Where(p => p.Status == "Success").Sum(p => p.Amount),
                SuccessCount = payments.Count(p => p.Status == "Success"),
                PendingCount = payments.Count(p => p.Status == "Pending"),
                FailedCount = payments.Count(p => p.Status == "Failed"),
                RecentPayments = payments
                    .OrderByDescending(p => p.CreatedAt)
                    .Take(5)
                    .Select(p => new PaymentSummaryViewModel
                    {
                        Id = p.Id,
                        Amount = p.Amount,
                        Method = p.Method,
                        Status = p.Status,
                        CreatedAt = p.CreatedAt
                    }).ToList()
            };


            stats.TotalSuccessAmount = stats.TotalAmount;


            stats.SuccessRate = stats.TotalPayments > 0
                ? Math.Round((double)stats.SuccessCount / stats.TotalPayments * 100, 1)
                : 0;

            return stats;
        }
    }
}
