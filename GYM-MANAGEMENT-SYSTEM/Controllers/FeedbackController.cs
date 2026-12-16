using GYM_MANAGEMENT_SYSTEM.Data;
using GYM_MANAGEMENT_SYSTEM.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace GYM_MANAGEMENT_SYSTEM.Controllers;

public class FeedbackController : Controller
{
    private readonly ApplicationDbContext _context;

    public FeedbackController(ApplicationDbContext context)
    {
        _context = context;
    }

    // Form đánh giá chung website
    [HttpGet]
    public IActionResult Submit() => View();

    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Submit(int rating, string? comment)
    {
        var userId = User.FindFirst(System.Security.Claims.ClaimTypes.NameIdentifier)?.Value ?? "guest";

        _context.Feedbacks.Add(new Feedback
        {
            UserId = userId,
            Type = "General",
            Rating = rating,
            Comment = comment,
            CreatedAt = DateTime.UtcNow
        });
        _context.SaveChanges();

        TempData["SuccessMessage"] = "Cảm ơn bạn đã gửi đánh giá!";
        return RedirectToAction("Submit");
    }

    // Trang Admin xem toàn bộ đánh giá
    [Authorize(Roles = "Admin")]
    public IActionResult Index(string? type)
    {
        var query = _context.Feedbacks.AsQueryable();
        if (!string.IsNullOrEmpty(type))
            query = query.Where(f => f.Type == type);

        var list = query.OrderByDescending(f => f.CreatedAt).ToList();

        ViewBag.AverageGeneralRating = _context.Feedbacks
            .Where(f => f.Type == "General")
            .Select(f => (double?)f.Rating)
            .Average() ?? 0;

        return View(list);
    }
}