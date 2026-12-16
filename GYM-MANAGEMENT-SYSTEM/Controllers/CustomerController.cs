using GYM_MANAGEMENT_SYSTEM.Services;
using GYM_MANAGEMENT_SYSTEM.ViewModels;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace GYM_MANAGEMENT_SYSTEM.Controllers;

[Authorize(Roles = "Admin")]
public class CustomerController : Controller
{
    private readonly ICustomerService _customerService;

    public CustomerController(ICustomerService customerService)
    {
        _customerService = customerService;
    }

    public async Task<IActionResult> Index() =>
        View(await _customerService.GetManagementDataAsync());

    [HttpGet]
    public async Task<IActionResult> Create() => View(await _customerService.GetCreateModelAsync());

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Create(CustomerCreateViewModel model)
    {
        if (ModelState.IsValid)
        {
            var result = await _customerService.CreateAsync(model);
            if (result.Succeeded)
            {
                TempData["SuccessMessage"] = "Đã thêm khách hàng.";
                return RedirectToAction(nameof(Index));
            }
            foreach (var error in result.Errors) ModelState.AddModelError(string.Empty, error);
        }
        model.Packages = (await _customerService.GetCreateModelAsync()).Packages;
        return View(model);
    }

    [HttpGet]
    public async Task<IActionResult> Edit(string id)
    {
        var model = await _customerService.GetEditModelAsync(id);
        return model == null ? NotFound() : View(model);
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Edit(CustomerEditViewModel model)
    {
        if (!ModelState.IsValid) return View(model);
        var result = await _customerService.UpdateAsync(model);
        if (result.Succeeded)
        {
            TempData["SuccessMessage"] = "Đã cập nhật khách hàng.";
            return RedirectToAction(nameof(Index));
        }
        foreach (var error in result.Errors) ModelState.AddModelError(string.Empty, error);
        return View(model);
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Disable(string id)
    {
        TempData[await _customerService.DisableAsync(id) ? "SuccessMessage" : "ErrorMessage"] =
            "Đã khóa khách hàng, hủy gói tập và vô hiệu hóa khuôn mặt.";
        return RedirectToAction(nameof(Index));
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Renew(int membershipId)
    {
        var success = await _customerService.RenewAsync(membershipId);
        TempData[success ? "SuccessMessage" : "ErrorMessage"] = success
            ? "Gia hạn gói tập thành công. Khách hàng có thể đăng ký lại khuôn mặt."
            : "Không thể gia hạn gói tập này.";
        return RedirectToAction(nameof(Index));
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Cancel(int membershipId)
    {
        var success = await _customerService.CancelAsync(membershipId);
        TempData[success ? "SuccessMessage" : "ErrorMessage"] = success
            ? "Đã hủy gói tập và xóa hồ sơ khuôn mặt."
            : "Không thể hủy gói tập này.";
        return RedirectToAction(nameof(Index));
    }
}
