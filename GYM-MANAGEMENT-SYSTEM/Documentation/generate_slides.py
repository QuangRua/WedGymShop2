from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


BASE = Path(__file__).parent
REPORT = BASE / "Bao_cao_do_an_Gym_Management_System_V2.docx"
OUTPUT = BASE / "Slide_thuyet_trinh_Gym_Management_System.pptx"

NAVY = RGBColor(17, 35, 64)
BLUE = RGBColor(23, 105, 170)
CYAN = RGBColor(29, 181, 190)
RED = RGBColor(221, 45, 67)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(242, 247, 251)
GRAY = RGBColor(94, 108, 125)
DARK = RGBColor(25, 31, 40)
GREEN = RGBColor(27, 153, 108)
ORANGE = RGBColor(242, 145, 38)


def add_rect(slide, x, y, w, h, fill, radius=False, line=None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = line or fill
    return shape


def add_text(slide, text, x, y, w, h, size=20, color=DARK, bold=False,
             align=PP_ALIGN.LEFT, font="Aptos", valign=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_bullets(slide, items, x, y, w, h, size=18, color=DARK):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.name = "Aptos"
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.space_after = Pt(10)
        p.line_spacing = 1.1
        p.text = "•  " + item
    return box


def add_title(slide, title, number=None, subtitle=None):
    add_rect(slide, 0, 0, 13.333, 0.12, CYAN)
    if number:
        add_text(slide, number, 0.55, 0.34, 0.7, 0.5, 15, CYAN, True)
    add_text(slide, title, 0.75 if not number else 1.25, 0.28,
             11.7, 0.58, 27, NAVY, True)
    if subtitle:
        add_text(slide, subtitle, 0.78, 0.88, 11.7, 0.35, 11.5, GRAY)


def add_footer(slide, idx):
    add_text(slide, "GYM MANAGEMENT SYSTEM", 0.55, 7.12, 4, 0.2, 9, GRAY, True)
    add_text(slide, str(idx), 12.2, 7.06, 0.5, 0.25, 10, GRAY, True, PP_ALIGN.RIGHT)


def add_pill(slide, text, x, y, w, color=BLUE):
    add_rect(slide, x, y, w, 0.43, color, True)
    add_text(slide, text, x, y + 0.02, w, 0.32, 11, WHITE, True,
             PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)


def image_streams():
    with ZipFile(REPORT) as z:
        names = sorted(
            [n for n in z.namelist() if n.startswith("word/media/image")],
            key=lambda n: int(Path(n).stem.replace("image", ""))
        )
        return [BytesIO(z.read(name)) for name in names]


def add_image_fit(slide, stream, x, y, w, h, border=True):
    stream.seek(0)
    with Image.open(stream) as im:
        iw, ih = im.size
    ratio = min(w / iw, h / ih)
    dw, dh = iw * ratio, ih * ratio
    px, py = x + (w - dw) / 2, y + (h - dh) / 2
    add_rect(slide, x, y, w, h, WHITE, True, RGBColor(211, 221, 230))
    stream.seek(0)
    slide.shapes.add_picture(stream, Inches(px), Inches(py), Inches(dw), Inches(dh))


def process(slide, steps, y=2.35):
    n = len(steps)
    width = 11.7 / n
    for i, (label, color) in enumerate(steps):
        x = 0.72 + i * width
        add_rect(slide, x, y, width - 0.25, 1.12, LIGHT, True, color)
        add_text(slide, str(i + 1), x + 0.12, y + 0.12, 0.38, 0.38,
                 13, WHITE, True, PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.08), Inches(y + 0.08), Inches(0.45), Inches(0.45))
        circle.fill.solid(); circle.fill.fore_color.rgb = color; circle.line.color.rgb = color
        add_text(slide, str(i + 1), x + 0.08, y + 0.095, 0.45, 0.25, 11, WHITE, True, PP_ALIGN.CENTER)
        add_text(slide, label, x + 0.12, y + 0.56, width - 0.5, 0.42, 13, NAVY, True, PP_ALIGN.CENTER)
        if i < n - 1:
            add_text(slide, "›", x + width - 0.24, y + 0.32, 0.32, 0.4, 26, CYAN, True, PP_ALIGN.CENTER)


def build():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    images = image_streams()

    # 1. Cover
    s = prs.slides.add_slide(blank)
    add_rect(s, 0, 0, 13.333, 7.5, NAVY)
    add_rect(s, 0, 0, 0.18, 7.5, CYAN)
    add_rect(s, 8.8, -0.5, 5.3, 8.3, BLUE)
    add_text(s, "ĐỒ ÁN CHUYÊN NGÀNH", 0.75, 0.72, 6.8, 0.4, 15, CYAN, True)
    add_text(s, "HỆ THỐNG QUẢN LÝ\nPHÒNG GYM", 0.75, 1.35, 7.4, 1.55, 34, WHITE, True)
    add_text(s, "Tích hợp nhận diện khuôn mặt, thanh toán VNPay\nvà trợ lý AI", 0.78, 3.05, 7.25, 0.78, 18, RGBColor(216, 230, 242))
    add_pill(s, "ASP.NET CORE MVC 8", 0.78, 4.25, 2.15, CYAN)
    add_pill(s, "SQL SERVER", 3.1, 4.25, 1.62, BLUE)
    add_pill(s, "QWEN + GEMINI", 4.9, 4.25, 2.05, RED)
    add_text(s, "Nhóm thực hiện: Phi · Quang Trung · Kiệt · Văn Quang · Hoàng Long", 0.78, 6.52, 7.7, 0.35, 12, WHITE)
    if images:
        add_image_fit(s, images[0], 9.35, 2.2, 3.55, 1.9, False)
    add_text(s, "Hà Nội · 08/2026", 9.35, 6.55, 3.2, 0.3, 12, WHITE, True, PP_ALIGN.RIGHT)

    # 2. Agenda
    s = prs.slides.add_slide(blank); add_title(s, "Nội dung trình bày", "01")
    agenda = [("01", "Bài toán & mục tiêu"), ("02", "Giải pháp & kiến trúc"),
              ("03", "Quy trình nghiệp vụ"), ("04", "Demo sản phẩm"),
              ("05", "Kiểm thử & kết quả"), ("06", "Kết luận & phát triển")]
    for i, (n, t) in enumerate(agenda):
        col, row = i % 2, i // 2
        x, y = 0.85 + col * 6.15, 1.45 + row * 1.55
        add_rect(s, x, y, 5.55, 1.12, LIGHT, True, RGBColor(218, 228, 237))
        add_text(s, n, x + 0.25, y + 0.3, 0.65, 0.35, 18, CYAN, True)
        add_text(s, t, x + 1.0, y + 0.27, 4.25, 0.42, 19, NAVY, True)
    add_footer(s, 2)

    # 3. Problem
    s = prs.slides.add_slide(blank); add_title(s, "Bài toán đặt ra", "02", "Vì sao phòng gym cần một hệ thống quản lý tập trung?")
    cards = [
        ("Dữ liệu phân tán", "Khách hàng, gói tập, lịch và thanh toán nằm ở nhiều nguồn.", RED),
        ("Khó kiểm soát hạn", "Dễ bỏ sót hội viên hết hạn hoặc đã hủy nhưng vẫn sử dụng.", ORANGE),
        ("Xung đột lịch", "Đặt lịch thủ công gây trùng giờ giữa khách và huấn luyện viên.", BLUE),
        ("Thiếu trải nghiệm số", "Khách cần thanh toán, điểm danh và tư vấn nhanh trên một nền tảng.", CYAN),
    ]
    for i, (h, body, c) in enumerate(cards):
        x = 0.72 + i * 3.12
        add_rect(s, x, 1.65, 2.78, 3.75, WHITE, True, RGBColor(220, 228, 235))
        add_rect(s, x, 1.65, 2.78, 0.12, c)
        add_text(s, f"0{i+1}", x + 0.22, 2.0, 0.7, 0.45, 24, c, True)
        add_text(s, h, x + 0.22, 2.65, 2.3, 0.65, 19, NAVY, True)
        add_text(s, body, x + 0.22, 3.48, 2.3, 1.25, 14, GRAY)
    add_text(s, "YÊU CẦU", 0.85, 5.85, 1.05, 0.34, 12, WHITE, True, PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 0.78, 5.78, 1.2, 0.45, NAVY, True)
    add_text(s, "Số hóa toàn bộ vòng đời hội viên, bảo đảm đúng quyền và có khả năng truy vết.", 2.15, 5.78, 10.2, 0.5, 18, NAVY, True)
    add_footer(s, 3)

    # 4 objectives
    s = prs.slides.add_slide(blank); add_title(s, "Mục tiêu và phạm vi", "03")
    add_text(s, "MỤC TIÊU", 0.78, 1.42, 2.2, 0.35, 14, CYAN, True)
    add_bullets(s, ["Tập trung hóa dữ liệu và quy trình vận hành", "Phân quyền rõ ràng theo ba nhóm người dùng", "Tăng trải nghiệm với QR, khuôn mặt và AI", "Bảo đảm kiến trúc dễ kiểm thử và mở rộng"], 0.78, 1.86, 5.35, 3.65, 17)
    add_rect(s, 6.55, 1.42, 5.95, 4.72, LIGHT, True, RGBColor(215, 226, 235))
    add_text(s, "3 VAI TRÒ", 6.9, 1.78, 2, 0.35, 14, NAVY, True)
    roles = [("ADMIN", "Quản trị toàn hệ thống", RED), ("TRAINER", "Lịch, học viên, chuyên môn", BLUE), ("MEMBER", "Gói tập, lịch, tiến độ", GREEN)]
    for i, (r, d, c) in enumerate(roles):
        y = 2.42 + i * 1.08
        add_pill(s, r, 6.9, y, 1.42, c)
        add_text(s, d, 8.62, y + 0.04, 3.4, 0.35, 16, NAVY, True)
    add_text(s, "Phạm vi: Web responsive · SQL Server · VNPay · Face attendance · AI Assistant", 6.9, 5.48, 4.8, 0.42, 13, GRAY)
    add_footer(s, 4)

    # 5 Feature map
    s = prs.slides.add_slide(blank); add_title(s, "Bản đồ chức năng", "04")
    features = [("Người dùng", "Identity · Role", RED), ("Hội viên", "Gói · Gia hạn · Hủy", ORANGE),
                ("Huấn luyện viên", "Hồ sơ · Lịch", BLUE), ("Đặt lịch", "Booking · Tiến độ", CYAN),
                ("Thanh toán", "VNPay · QR", GREEN), ("Khuôn mặt", "Đăng ký · Điểm danh", BLUE),
                ("Trợ lý AI", "RAG · Qwen · Gemini", RED), ("Dashboard", "Thống kê · Theo dõi", ORANGE)]
    for i, (h, d, c) in enumerate(features):
        col, row = i % 4, i // 4
        x, y = 0.65 + col * 3.15, 1.55 + row * 2.3
        add_rect(s, x, y, 2.83, 1.76, WHITE, True, RGBColor(218, 228, 236))
        add_rect(s, x + 0.18, y + 0.25, 0.12, 1.16, c, True)
        add_text(s, h, x + 0.52, y + 0.3, 2.05, 0.45, 18, NAVY, True)
        add_text(s, d, x + 0.52, y + 0.9, 2.0, 0.42, 13, GRAY)
    add_footer(s, 5)

    # 6 Architecture
    s = prs.slides.add_slide(blank); add_title(s, "Kiến trúc hệ thống", "05", "Controller → Service → Repository → Entity Framework Core")
    layers = [("PRESENTATION", "Razor View · ViewModel · Controller", BLUE), ("BUSINESS", "Service · Validation · Business rules", CYAN),
              ("DATA ACCESS", "Repository · EF Core", GREEN), ("PERSISTENCE", "SQL Server 2022 · Migration", NAVY)]
    for i, (h, d, c) in enumerate(layers):
        y = 1.45 + i * 1.18
        add_rect(s, 0.85, y, 7.45, 0.86, c, True)
        add_text(s, h, 1.15, y + 0.17, 2.05, 0.35, 15, WHITE, True)
        add_text(s, d, 3.35, y + 0.17, 4.4, 0.35, 15, WHITE)
        if i < 3: add_text(s, "↓", 4.3, y + 0.84, 0.5, 0.35, 19, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 8.85, 1.45, 3.65, 4.4, LIGHT, True, RGBColor(215, 226, 235))
    add_text(s, "TÍCH HỢP NGOÀI", 9.18, 1.82, 3, 0.35, 15, NAVY, True)
    for i, (t, c) in enumerate([("VNPay", RED), ("Qwen Server", BLUE), ("Gemini API", CYAN), ("Camera trình duyệt", GREEN)]):
        add_pill(s, t, 9.18, 2.48 + i * 0.72, 2.92, c)
    add_text(s, "Controllers mỏng · Logic tại Service · Dữ liệu qua Repository", 0.95, 6.38, 11.4, 0.42, 18, NAVY, True, PP_ALIGN.CENTER)
    add_footer(s, 6)

    # 7 Tech/data
    s = prs.slides.add_slide(blank); add_title(s, "Công nghệ và dữ liệu", "06")
    tech = [("ASP.NET Core MVC 8", "Backend & Razor View"), ("EF Core 8", "ORM & Migration"), ("SQL Server 2022", "Cơ sở dữ liệu"),
            ("ASP.NET Identity", "Xác thực & phân quyền"), ("Bootstrap 5", "Giao diện responsive"), ("MSTest + Moq", "Kiểm thử tự động")]
    for i, (h, d) in enumerate(tech):
        col, row = i % 2, i // 2
        x, y = 0.75 + col * 4.25, 1.48 + row * 1.25
        add_rect(s, x, y, 3.85, 0.92, LIGHT, True, RGBColor(218, 228, 236))
        add_text(s, h, x + 0.22, y + 0.17, 2.15, 0.3, 15, NAVY, True)
        add_text(s, d, x + 2.38, y + 0.2, 1.25, 0.35, 11.5, GRAY, False, PP_ALIGN.RIGHT)
    add_rect(s, 9.35, 1.48, 3.15, 3.42, NAVY, True)
    add_text(s, "15", 9.65, 1.92, 2.55, 0.72, 38, CYAN, True, PP_ALIGN.CENTER)
    add_text(s, "DbSet nghiệp vụ", 9.65, 2.68, 2.55, 0.35, 15, WHITE, True, PP_ALIGN.CENTER)
    add_text(s, "67", 9.65, 3.32, 2.55, 0.62, 32, WHITE, True, PP_ALIGN.CENTER)
    add_text(s, "Razor View", 9.65, 4.0, 2.55, 0.35, 14, RGBColor(216, 230, 242), True, PP_ALIGN.CENTER)
    add_text(s, "Dữ liệu chính: Users · Memberships · Trainers · Bookings · Payments · FaceProfiles · ChatHistories", 0.8, 5.65, 11.6, 0.65, 17, NAVY, True, PP_ALIGN.CENTER)
    add_footer(s, 7)

    # 8 Membership workflow
    s = prs.slides.add_slide(blank); add_title(s, "Quy trình hội viên", "07", "Từ đăng ký đến gia hạn hoặc hủy quyền sử dụng")
    process(s, [("Đăng ký", BLUE), ("Chọn gói", CYAN), ("Thanh toán", ORANGE), ("Kích hoạt", GREEN), ("Sử dụng", BLUE)])
    add_rect(s, 0.85, 4.25, 5.55, 1.35, RGBColor(232, 247, 240), True, GREEN)
    add_text(s, "GIA HẠN", 1.15, 4.55, 1.3, 0.34, 15, GREEN, True)
    add_text(s, "Cập nhật thời hạn → tiếp tục sử dụng", 2.55, 4.48, 3.4, 0.5, 16, NAVY, True)
    add_rect(s, 6.92, 4.25, 5.55, 1.35, RGBColor(252, 237, 239), True, RED)
    add_text(s, "HỦY/HẾT HẠN", 7.2, 4.55, 1.75, 0.34, 15, RED, True)
    add_text(s, "Chặn điểm danh khuôn mặt", 9.1, 4.48, 2.9, 0.5, 16, NAVY, True)
    add_text(s, "Quy tắc trọng tâm: quyền vào phòng tập luôn được kiểm tra theo trạng thái Membership hiện tại.", 0.95, 6.18, 11.4, 0.42, 17, NAVY, True, PP_ALIGN.CENTER)
    add_footer(s, 8)

    # 9 Booking + face
    s = prs.slides.add_slide(blank); add_title(s, "Đặt lịch và điểm danh khuôn mặt", "08")
    add_text(s, "ĐẶT LỊCH HLV", 0.78, 1.4, 5.5, 0.35, 15, BLUE, True)
    process(s, [("Chọn HLV", BLUE), ("Chọn giờ", CYAN), ("Kiểm tra", ORANGE), ("Tạo lịch", GREEN)], y=2.0)
    add_text(s, "ĐIỂM DANH", 0.78, 3.72, 5.5, 0.35, 15, RED, True)
    process(s, [("Mở camera", BLUE), ("Đối sánh", CYAN), ("Kiểm quyền", ORANGE), ("Ghi nhận", GREEN)], y=4.3)
    add_text(s, "Kiểm tra kép: nhận diện đúng người + còn quyền sử dụng", 2.15, 6.15, 9, 0.42, 18, NAVY, True, PP_ALIGN.CENTER)
    add_footer(s, 9)

    # 10 Payment
    s = prs.slides.add_slide(blank); add_title(s, "Quy trình thanh toán VNPay/QR", "09")
    process(s, [("Chọn gói", BLUE), ("Tạo Payment", CYAN), ("Quét/Thanh toán", ORANGE), ("Xác minh", RED), ("Cập nhật", GREEN)], y=1.75)
    add_rect(s, 0.9, 3.7, 3.65, 1.62, LIGHT, True, BLUE)
    add_text(s, "01  BẢO MẬT", 1.18, 4.0, 2.8, 0.35, 15, BLUE, True)
    add_text(s, "Kiểm tra chữ ký callback", 1.18, 4.55, 2.9, 0.35, 15, NAVY, True)
    add_rect(s, 4.85, 3.7, 3.65, 1.62, LIGHT, True, RED)
    add_text(s, "02  AN TOÀN LỖI", 5.13, 4.0, 2.8, 0.35, 15, RED, True)
    add_text(s, "Không còn NullReferenceException", 5.13, 4.55, 2.95, 0.35, 15, NAVY, True)
    add_rect(s, 8.8, 3.7, 3.65, 1.62, LIGHT, True, GREEN)
    add_text(s, "03  NHẤT QUÁN", 9.08, 4.0, 2.8, 0.35, 15, GREEN, True)
    add_text(s, "Chỉ kích hoạt khi hợp lệ", 9.08, 4.55, 2.9, 0.35, 15, NAVY, True)
    add_text(s, "QR mô phỏng dùng cho demo; giao dịch thật bắt buộc xác minh từ VNPay.", 1.45, 6.15, 10.4, 0.45, 17, NAVY, True, PP_ALIGN.CENTER)
    add_footer(s, 10)

    # 11 AI
    s = prs.slides.add_slide(blank); add_title(s, "Trợ lý AI Fitness", "10", "RAG + Qwen 2.5/LoRA + Gemini fallback")
    process(s, [("Câu hỏi", BLUE), ("Truy xuất KB", CYAN), ("Qwen", NAVY), ("Đánh giá", ORANGE), ("Gemini", RED), ("Trả lời", GREEN)], y=1.55)
    add_rect(s, 0.85, 3.48, 5.7, 2.05, LIGHT, True, RGBColor(215, 226, 235))
    add_text(s, "TRẢI NGHIỆM", 1.18, 3.82, 2.0, 0.35, 14, BLUE, True)
    add_bullets(s, ["Hộp chat nhỏ xuất hiện trên layout", "Giữ ngữ cảnh theo phiên", "Lưu lịch sử và bản tóm tắt"], 1.15, 4.25, 4.9, 1.1, 14)
    add_rect(s, 6.82, 3.48, 5.65, 2.05, LIGHT, True, RGBColor(215, 226, 235))
    add_text(s, "AN TOÀN & CHẤT LƯỢNG", 7.15, 3.82, 2.8, 0.35, 14, RED, True)
    add_bullets(s, ["API key lưu ngoài mã nguồn", "Có cơ chế dự phòng", "Không thay thế tư vấn y khoa"], 7.12, 4.25, 4.85, 1.1, 14)
    add_footer(s, 11)

    # 12-14 product screenshots from report
    captions = [
        "Trang chủ", "Đăng nhập & phân quyền", "Dashboard quản trị", "Quản lý khách hàng",
        "Quản lý huấn luyện viên", "Đăng ký khuôn mặt", "Điểm danh khuôn mặt",
        "Thanh toán VNPay QR", "Trợ lý AI", "Cổng huấn luyện viên"
    ]
    demo_images = images[1:11]
    for slide_no, start in enumerate((0, 4, 8), 12):
        s = prs.slides.add_slide(blank)
        add_title(s, "Demo giao diện sản phẩm", f"{slide_no-1:02d}", f"Nhóm màn hình {1 + start // 4}")
        batch = demo_images[start:start+4]
        for j, im in enumerate(batch):
            col, row = j % 2, j // 2
            x, y = 0.68 + col * 6.35, 1.35 + row * 2.62
            add_image_fit(s, im, x, y, 5.95, 2.05)
            add_text(s, captions[start+j], x, y + 2.1, 5.95, 0.3, 13, NAVY, True, PP_ALIGN.CENTER)
        add_footer(s, slide_no)

    # 15 testing
    s = prs.slides.add_slide(blank); add_title(s, "Kiểm thử và kết quả", "14")
    add_rect(s, 0.78, 1.42, 4.1, 4.45, NAVY, True)
    add_text(s, "44/44", 1.15, 2.0, 3.35, 0.9, 42, CYAN, True, PP_ALIGN.CENTER)
    add_text(s, "CA KIỂM THỬ ĐẠT", 1.15, 3.0, 3.35, 0.4, 16, WHITE, True, PP_ALIGN.CENTER)
    add_text(s, "MSTest · Moq · coverlet", 1.15, 3.65, 3.35, 0.35, 14, RGBColor(216, 230, 242), False, PP_ALIGN.CENTER)
    add_text(s, "Booking\nMembership\nRenewal\nPayment", 1.15, 4.35, 3.35, 1.05, 15, WHITE, True, PP_ALIGN.CENTER)
    add_text(s, "KỊCH BẢN NGHIỆP VỤ", 5.45, 1.52, 3.0, 0.35, 15, BLUE, True)
    add_bullets(s, ["Phân quyền đúng cho Admin, HLV và khách", "Gia hạn/hủy đồng bộ với quyền điểm danh", "Callback sai chữ ký không xác nhận thanh toán", "Dữ liệu Payment cũ không gây lỗi null", "Widget AI hiển thị qua layout chung"], 5.4, 2.02, 6.55, 3.35, 17)
    add_rect(s, 5.45, 5.55, 6.45, 0.72, RGBColor(232, 247, 240), True, GREEN)
    add_text(s, "Kết quả: các luồng nghiệp vụ trọng tâm hoạt động ổn định", 5.65, 5.75, 6.05, 0.32, 15, GREEN, True, PP_ALIGN.CENTER)
    add_footer(s, 15)

    # 16 result
    s = prs.slides.add_slide(blank); add_title(s, "Kết quả đạt được", "15")
    results = [("Đầy đủ nghiệp vụ", "Tài khoản → hội viên → lịch → thanh toán", GREEN),
               ("Kiến trúc rõ ràng", "Service + Repository + EF Core", BLUE),
               ("Trải nghiệm hiện đại", "QR · khuôn mặt · AI chat", CYAN),
               ("Bảo mật theo vai trò", "Identity · Authorize · callback validation", RED)]
    for i, (h, d, c) in enumerate(results):
        x, y = 0.82 + (i % 2) * 6.12, 1.5 + (i // 2) * 2.15
        add_rect(s, x, y, 5.62, 1.7, LIGHT, True, c)
        add_rect(s, x + 0.25, y + 0.3, 0.12, 1.03, c, True)
        add_text(s, h, x + 0.65, y + 0.32, 4.45, 0.42, 19, NAVY, True)
        add_text(s, d, x + 0.65, y + 0.92, 4.45, 0.42, 14, GRAY)
    add_text(s, "Sản phẩm đáp ứng mục tiêu số hóa vận hành phòng gym và tạo nền tảng để mở rộng triển khai thực tế.", 1.0, 6.12, 11.25, 0.55, 18, NAVY, True, PP_ALIGN.CENTER)
    add_footer(s, 16)

    # 17 roadmap
    s = prs.slides.add_slide(blank); add_title(s, "Hạn chế và hướng phát triển", "16")
    add_text(s, "HẠN CHẾ", 0.8, 1.38, 5.55, 0.4, 15, RED, True)
    add_bullets(s, ["QR mô phỏng chưa thay thế thanh toán thật", "Face recognition phụ thuộc camera và ánh sáng", "Chưa có CI/CD và kiểm thử giao diện đầy đủ", "AI cần đánh giá định lượng và trích dẫn nguồn"], 0.8, 1.9, 5.6, 3.7, 17)
    add_rect(s, 6.55, 1.35, 5.95, 4.92, LIGHT, True, RGBColor(215, 226, 235))
    add_text(s, "HƯỚNG PHÁT TRIỂN", 6.9, 1.72, 3.0, 0.4, 15, GREEN, True)
    add_bullets(s, ["Thông báo hết hạn và lịch tập", "Audit log & soft delete", "Liveness detection", "Đối soát VNPay tự động", "Dashboard nâng cao", "CI/CD & giám sát production"], 6.86, 2.25, 5.0, 3.55, 16)
    add_footer(s, 17)

    # 18 conclusion
    s = prs.slides.add_slide(blank)
    add_rect(s, 0, 0, 13.333, 7.5, NAVY)
    add_rect(s, 0, 0, 13.333, 0.15, CYAN)
    add_text(s, "KẾT LUẬN", 0.85, 0.75, 4.5, 0.45, 16, CYAN, True)
    add_text(s, "Một nền tảng quản lý gym\nđồng bộ, an toàn và thông minh", 0.85, 1.45, 8.8, 1.25, 31, WHITE, True)
    add_text(s, "Quản lý tập trung", 0.88, 3.25, 2.35, 0.35, 16, WHITE, True)
    add_text(s, "Phân quyền rõ ràng", 3.72, 3.25, 2.55, 0.35, 16, WHITE, True)
    add_text(s, "Thanh toán an toàn", 6.65, 3.25, 2.55, 0.35, 16, WHITE, True)
    add_text(s, "AI hỗ trợ 24/7", 9.52, 3.25, 2.2, 0.35, 16, WHITE, True)
    add_rect(s, 0.85, 4.45, 11.65, 0.02, CYAN)
    add_text(s, "XIN CẢM ƠN!", 0.85, 5.2, 7.0, 0.75, 34, CYAN, True)
    add_text(s, "Q&A", 9.25, 5.05, 2.6, 0.9, 42, WHITE, True, PP_ALIGN.RIGHT)
    add_text(s, "Nhóm Gym Management System · 2026", 0.88, 6.62, 5.2, 0.3, 12, RGBColor(190, 209, 225))

    prs.core_properties.title = "Slide thuyết trình - Gym Management System"
    prs.core_properties.subject = "Đồ án ASP.NET Core MVC tích hợp VNPay, nhận diện khuôn mặt và AI"
    prs.core_properties.author = "Nhóm Gym Management System"
    prs.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
