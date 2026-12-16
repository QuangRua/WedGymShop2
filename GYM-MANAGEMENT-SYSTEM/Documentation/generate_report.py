from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


OUT = Path(__file__).with_name("Bao_cao_do_an_Gym_Management_System_V2.docx")


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text, bold=False, size=11, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    r = p.add_run(str(text))
    r.bold = bold
    r.font.name = "Times New Roman"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    r.font.size = Pt(size)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_field(paragraph, instruction):
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, separate, end])


def page_break(doc):
    doc.add_page_break()


def add_body(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(1)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    if bold_prefix and text.startswith(bold_prefix):
        p.add_run(bold_prefix).bold = True
        p.add_run(text[len(bold_prefix):])
    else:
        p.add_run(text)
    return p


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.line_spacing = 1.35
        p.add_run(item)


def add_numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.line_spacing = 1.35
        p.add_run(item)


def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], h, True, 10.5, WD_ALIGN_PARAGRAPH.CENTER)
        set_cell_shading(table.rows[0].cells[i], "D9EAF7")
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], value, False, 10.5)
    if widths:
        for row in table.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Cm(width)
    doc.add_paragraph()
    return table


def add_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(11)


def add_image_placeholder(doc, title, suggested_image, description):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    cell = table.cell(0, 0)
    cell.width = Cm(15)
    set_cell_shading(cell, "F2F2F2")
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(34)
    p.paragraph_format.space_after = Pt(34)
    r = p.add_run(f"VỊ TRÍ CHÈN ẢNH\n{suggested_image}")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(110, 110, 110)
    add_caption(doc, title)
    add_body(doc, description)


def add_workflow(doc, title, actors, steps, result):
    doc.add_heading(title, level=3)
    add_body(doc, f"Tác nhân: {actors}", bold_prefix="Tác nhân:")
    rows = []
    for index, step in enumerate(steps, 1):
        rows.append((str(index), step))
    add_table(doc, ["Bước", "Nội dung xử lý"], rows, [2, 13])
    add_body(doc, f"Kết quả: {result}", bold_prefix="Kết quả:")


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.page_height = Cm(29.7)
    sec.page_width = Cm(21)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.5)
    sec.left_margin = Cm(3.2)
    sec.right_margin = Cm(2.2)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(13)

    for name, size, color, before, after in [
        ("Title", 20, "B00020", 0, 12),
        ("Heading 1", 16, "000000", 16, 10),
        ("Heading 2", 14, "000000", 12, 6),
        ("Heading 3", 13, "000000", 8, 4),
    ]:
        st = doc.styles[name]
        st.font.name = "Times New Roman"
        st._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = RGBColor.from_string(color)
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
        if name == "Heading 1":
            st.paragraph_format.page_break_before = True

    # Cover page
    for text, size, bold, space in [
        ("BỘ GIÁO DỤC VÀ ĐÀO TẠO", 14, True, 0),
        ("TRƯỜNG ĐẠI HỌC CMC", 15, True, 4),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(space)
        r = p.add_run(text)
        r.bold = bold
        r.font.size = Pt(size)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(30)
    r = p.add_run("[LOGO TRƯỜNG ĐẠI HỌC CMC]")
    r.italic = True
    r.font.color.rgb = RGBColor(120, 120, 120)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(28)
    r = p.add_run("ĐỒ ÁN CHUYÊN NGÀNH")
    r.bold = True
    r.font.size = Pt(19)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("TÊN ĐỀ TÀI")
    r.bold = True
    r.font.size = Pt(14)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(26)
    r = p.add_run("XÂY DỰNG HỆ THỐNG QUẢN LÝ PHÒNG GYM\nTÍCH HỢP NHẬN DIỆN KHUÔN MẶT, THANH TOÁN VNPAY\nVÀ TRỢ LÝ AI")
    r.bold = True
    r.font.size = Pt(18)
    r.font.color.rgb = RGBColor(176, 0, 32)

    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_cell_text(table.cell(0, 0), "Nhóm sinh viên thực hiện", True, 12)
    set_cell_text(table.cell(0, 1), "MSSV", True, 12)
    members = ["Phi", "Quang Trung", "Kiệt", "Văn Quang", "Hoàng Long"]
    for member in members:
        cells = table.add_row().cells
        set_cell_text(cells[0], member, False, 12)
        set_cell_text(cells[1], "........................", False, 12, WD_ALIGN_PARAGRAPH.CENTER)
    for row in table.rows:
        row.cells[0].width = Cm(8)
        row.cells[1].width = Cm(5)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(14)
    p.add_run("Giảng viên hướng dẫn: ........................................................").bold = True
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(34)
    r = p.add_run("Hà Nội, tháng 8 - 2026")
    r.bold = True
    r.font.size = Pt(13)

    # Footer with page number
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(footer, "PAGE")

    page_break(doc)
    h = doc.add_heading("MỤC LỤC", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.page_break_before = False
    toc = doc.add_paragraph()
    add_field(toc, 'TOC \\o "1-3" \\h \\z \\u')
    add_body(doc, "Lưu ý: nhấn Ctrl+A và F9 trong Microsoft Word để cập nhật mục lục và số trang sau khi chỉnh sửa nội dung.")

    doc.add_heading("MỞ ĐẦU", level=1)
    add_body(doc, "Chuyển đổi số đang tác động trực tiếp tới cách các phòng tập thể hình vận hành và phục vụ hội viên. Khi số lượng khách hàng, huấn luyện viên và gói dịch vụ tăng lên, việc quản lý bằng sổ sách hoặc các bảng tính rời rạc gây khó khăn trong kiểm soát thời hạn hội viên, lịch tập, doanh thu, chấm công và chất lượng chăm sóc khách hàng. Bên cạnh đó, người tập ngày càng kỳ vọng một trải nghiệm liền mạch: đăng ký trực tuyến, thanh toán không tiền mặt, đặt lịch với huấn luyện viên, theo dõi tiến độ và nhận tư vấn nhanh chóng.")
    add_body(doc, "Đề tài xây dựng Hệ thống quản lý phòng Gym trên nền tảng web nhằm tập trung hóa dữ liệu và số hóa các quy trình nghiệp vụ cốt lõi. Hệ thống sử dụng ASP.NET Core MVC 8, Entity Framework Core và SQL Server; áp dụng ASP.NET Identity để xác thực, phân quyền theo vai trò; tích hợp VNPay cho thanh toán; hỗ trợ đăng ký và quét khuôn mặt cho nghiệp vụ điểm danh; đồng thời cung cấp trợ lý AI tư vấn kiến thức tập luyện theo kiến trúc truy xuất tri thức, mô hình Qwen và Gemini dự phòng.")
    add_body(doc, "Báo cáo trình bày bối cảnh và bài toán, giải pháp kiến trúc và công nghệ, kết quả cài đặt - kiểm thử, những hạn chế còn tồn tại và hướng phát triển của hệ thống. Nội dung được tổng hợp từ mã nguồn và trạng thái chức năng thực tế của dự án tại thời điểm tháng 8 năm 2026.")

    doc.add_heading("CHƯƠNG 1. GIỚI THIỆU BÀI TOÁN", level=1)
    doc.add_heading("1.1. Giới thiệu tổng quan", level=2)
    add_body(doc, "Phòng gym là mô hình dịch vụ có nhiều đối tượng tương tác và dữ liệu biến động thường xuyên. Quản trị viên cần quản lý khách hàng, huấn luyện viên, gói tập, lịch làm việc, lượt đặt lịch, thanh toán và thống kê. Huấn luyện viên cần theo dõi lịch, học viên và tiến độ tập luyện. Khách hàng cần quản lý hồ sơ, mua hoặc gia hạn gói, đặt lịch, ghi nhận kết quả tập và tra cứu kiến thức sức khỏe.")
    add_body(doc, "Nếu các nghiệp vụ được vận hành tách rời, nhân viên dễ bỏ sót hội viên sắp hết hạn, xác nhận sai trạng thái thanh toán, xếp trùng lịch huấn luyện viên hoặc cho phép tài khoản đã hủy tiếp tục sử dụng dịch vụ. Dữ liệu phân tán cũng làm giảm độ tin cậy của báo cáo quản trị và gây khó khăn khi truy vết sự cố.")
    doc.add_heading("1.2. Bài toán đề xuất", level=2)
    add_body(doc, "Bài toán đặt ra là xây dựng một ứng dụng web thống nhất, đáp ứng các yêu cầu chức năng và phi chức năng sau:")
    add_bullets(doc, [
        "Quản lý tài khoản và phân quyền rõ ràng cho Admin, Trainer và Member.",
        "Quản lý khách hàng với thao tác thêm, sửa, xóa, gia hạn và hủy tư cách hội viên; hội viên bị hủy hoặc hết hạn không được phép điểm danh bằng khuôn mặt.",
        "Quản lý hồ sơ, chuyên môn, lịch làm việc và điểm danh của huấn luyện viên.",
        "Quản lý gói tập, đăng ký hội viên, đặt lịch, tiến độ tập luyện và phản hồi.",
        "Tạo yêu cầu thanh toán VNPay, kiểm tra chữ ký callback và ghi nhận lịch sử giao dịch; hỗ trợ luồng QR mô phỏng trong môi trường trình diễn.",
        "Đăng ký khuôn mặt theo từng nhóm khách hàng/huấn luyện viên và xử lý điểm danh có kiểm tra quyền sử dụng.",
        "Cung cấp trợ lý AI dạng hộp chat nhỏ trên toàn hệ thống, sử dụng kho tri thức nội bộ và lưu lịch sử trò chuyện.",
        "Bảo đảm dữ liệu được truy cập qua Entity Framework Core, mật khẩu được băm bởi Identity và các chức năng nhạy cảm được bảo vệ theo vai trò."
    ])
    doc.add_heading("1.3. Phạm vi và đối tượng sử dụng", level=2)
    add_table(doc, ["Vai trò", "Nhu cầu chính", "Phạm vi truy cập"], [
        ("Quản trị viên", "Theo dõi hoạt động và quản lý toàn bộ dữ liệu nghiệp vụ", "Dashboard; khách hàng; HLV; gói tập; lịch; điểm danh; thanh toán"),
        ("Huấn luyện viên", "Quản lý lịch và hoạt động chuyên môn", "Cổng HLV; lịch; học viên; điểm danh; cập nhật nội dung được cấp quyền"),
        ("Khách hàng", "Sử dụng dịch vụ gym trực tuyến", "Hồ sơ; gói tập; đặt lịch; thanh toán; tiến độ; điểm danh; trợ lý AI"),
        ("Khách chưa đăng nhập", "Tìm hiểu dịch vụ", "Trang chủ; thông tin công khai; đăng nhập/đăng ký")
    ], [3, 6, 7])
    doc.add_heading("1.4. Kế hoạch thực hiện", level=2)
    add_table(doc, ["Nội dung thực hiện", "Sản phẩm cần đạt", "Người phụ trách", "Thời gian"], [
        ("Phân tích yêu cầu, mô hình dữ liệu", "Đặc tả nghiệp vụ, mô hình thực thể", "Kiệt, Quang Trung", "Tuần 1-2"),
        ("Xác thực và phân quyền", "Đăng nhập, đăng ký, vai trò", "Quang Trung", "Tuần 3"),
        ("Hội viên, gói tập, HLV", "CRUD và quy trình nghiệp vụ", "Quang Trung, Phi", "Tuần 4-6"),
        ("Đặt lịch, tiến độ, thống kê", "Booking, workout, dashboard", "Kiệt", "Tuần 7-8"),
        ("Thanh toán VNPay", "Tạo giao dịch, callback, nhật ký", "Quang Trung", "Tuần 9"),
        ("Nhận diện khuôn mặt", "Đăng ký và điểm danh theo vai trò", "Phi, Kiệt", "Tuần 10"),
        ("Trợ lý AI và kho tri thức", "RAG, Qwen, Gemini fallback", "Phi, Văn Quang", "Tuần 11-12"),
        ("Kiểm thử, hoàn thiện báo cáo", "Bản chạy ổn định, tài liệu", "Hoàng Long, Văn Quang", "Tuần 13-14")
    ], [4.6, 4.6, 3.2, 2.2])

    doc.add_heading("CHƯƠNG 2. GIẢI PHÁP THỰC HIỆN", level=1)
    doc.add_heading("2.1. Công nghệ sử dụng", level=2)
    add_table(doc, ["Thành phần", "Công nghệ", "Vai trò"], [
        ("Giao diện", "Razor View, HTML, CSS, JavaScript, Bootstrap 5", "Hiển thị đáp ứng và tương tác phía trình duyệt"),
        ("Ứng dụng", "ASP.NET Core MVC 8, C#", "Xử lý yêu cầu web và điều phối nghiệp vụ"),
        ("Dữ liệu", "SQL Server 2022, Entity Framework Core 8", "Lưu trữ quan hệ và ánh xạ đối tượng"),
        ("Xác thực", "ASP.NET Core Identity, Cookie Authentication", "Băm mật khẩu, đăng nhập và phân quyền"),
        ("Thanh toán", "VNPay, QRCoder", "Thanh toán trực tuyến và mã QR trình diễn"),
        ("Trí tuệ nhân tạo", "Qwen 2.5, LoRA, RAG, Gemini API", "Tư vấn kiến thức và cơ chế dự phòng"),
        ("Kiểm thử", "MSTest, Moq, coverlet", "Kiểm thử đơn vị và đo bao phủ")
    ], [3.1, 5.2, 6.8])
    doc.add_heading("2.2. Kiến trúc hệ thống", level=2)
    add_body(doc, "Hệ thống áp dụng kiến trúc phân lớp. Trình duyệt gửi yêu cầu tới Controller; Controller nhận dữ liệu qua ViewModel, kiểm tra trạng thái mô hình và gọi Service. Service chịu trách nhiệm quy tắc nghiệp vụ, sau đó sử dụng Repository để truy cập dữ liệu. Repository làm việc với ApplicationDbContext thông qua Entity Framework Core và SQL Server. Cấu trúc này giúp giảm phụ thuộc, thuận lợi cho kiểm thử và bảo trì.")
    arch = add_table(doc, ["Tầng", "Trách nhiệm"], [
        ("Presentation", "Razor View, ViewModel và Controller; hiển thị và tiếp nhận thao tác"),
        ("Business", "Service; kiểm tra quy tắc nghiệp vụ và điều phối quy trình"),
        ("Data Access", "Repository; truy vấn và cập nhật thực thể qua EF Core"),
        ("Persistence", "ApplicationDbContext, migration và SQL Server"),
        ("Integration", "VNPay, máy chủ Qwen và Gemini API")
    ], [4, 11])
    add_caption(doc, "Bảng 2.1. Phân lớp kiến trúc của hệ thống")
    doc.add_heading("2.3. Thiết kế dữ liệu", level=2)
    add_body(doc, "ApplicationDbContext kế thừa IdentityDbContext để kết hợp dữ liệu xác thực với dữ liệu nghiệp vụ. Các bảng chính gồm Users, UserProfiles, MembershipPackages, Memberships, Trainers, TrainerSchedules, TrainerAttendances, Bookings, Payments, WorkoutProgresses, FaceProfiles, FAQs, ChatSessions, ChatHistories, ChatSummaries và Feedbacks. Migration của Entity Framework Core được sử dụng để quản lý thay đổi lược đồ.")
    add_table(doc, ["Nhóm dữ liệu", "Thực thể tiêu biểu", "Quan hệ nghiệp vụ"], [
        ("Người dùng", "ApplicationUser, UserProfile", "Một tài khoản có hồ sơ và một hoặc nhiều vai trò"),
        ("Hội viên", "Membership, MembershipPackage", "Hội viên đăng ký một gói trong một khoảng hiệu lực"),
        ("Huấn luyện", "Trainer, TrainerSchedule, Booking", "HLV có lịch; khách đặt buổi tập theo lịch khả dụng"),
        ("Theo dõi", "WorkoutProgress, TrainerAttendance", "Ghi nhận tiến độ khách và công HLV"),
        ("Thanh toán", "Payment", "Gắn giao dịch với người dùng/gói và trạng thái xác nhận"),
        ("Khuôn mặt", "FaceProfile", "Lưu mẫu nhận diện phục vụ điểm danh"),
        ("AI", "FAQ, ChatSession, ChatHistory, ChatSummary", "Kho tri thức và lịch sử hội thoại")
    ], [3, 5, 7])
    doc.add_heading("2.4. Xác thực, phân quyền và bảo mật", level=2)
    add_body(doc, "ASP.NET Identity đảm nhiệm tạo tài khoản, băm mật khẩu và kiểm soát đăng nhập. Ứng dụng yêu cầu mật khẩu tối thiểu sáu ký tự, có chữ hoa, chữ thường và chữ số; khóa tài khoản năm phút sau năm lần đăng nhập thất bại; email là duy nhất. Cookie xác thực có thời hạn một ngày và cơ chế sliding expiration.")
    add_body(doc, "Các Controller và action được gắn thuộc tính Authorize theo phạm vi. Dashboard, quản lý khách hàng, gói tập, lịch và các thao tác quản trị chỉ dành cho Admin. TrainerPortal chỉ dành cho Trainer. Các chức năng cá nhân như hồ sơ, đặt lịch và tiến độ yêu cầu người dùng đã đăng nhập. Các thao tác POST cần sử dụng token chống giả mạo yêu cầu và kiểm tra ModelState.")
    add_body(doc, "Khóa API của dịch vụ AI không được ghi vào mã nguồn hay báo cáo. Trong môi trường phát triển, khóa được lưu bằng .NET User Secrets hoặc biến môi trường. Với VNPay, callback phải được xác minh chữ ký trước khi cập nhật giao dịch; hệ thống không lưu dữ liệu thẻ hoặc thông tin thanh toán nhạy cảm.")
    doc.add_heading("2.5. Các phân hệ chức năng", level=2)
    doc.add_heading("2.5.1. Quản lý khách hàng và hội viên", level=3)
    add_body(doc, "Màn hình quản lý khách hàng dành cho Admin có giao diện thống nhất với quản lý HLV. Danh sách hỗ trợ tìm kiếm và hiển thị trạng thái gói tập. Quản trị viên có thể thêm, sửa, xóa, gia hạn hoặc hủy hội viên. Quy tắc hủy được liên kết với quyền điểm danh: khách không còn gói hợp lệ hoặc đã bị hủy sẽ không thể quét khuôn mặt để vào phòng tập.")
    doc.add_heading("2.5.2. Quản lý huấn luyện viên", level=3)
    add_body(doc, "Phân hệ HLV lưu hồ sơ, chuyên môn, mô tả và trạng thái hoạt động. Admin quản lý danh sách và lịch làm việc. HLV đăng nhập qua cổng riêng để xem lịch, học viên và thực hiện các nghiệp vụ chuyên môn được cấp quyền. Đăng ký khuôn mặt được tách riêng cho HLV và khách hàng nhằm tránh chọn nhầm đối tượng.")
    doc.add_heading("2.5.3. Đặt lịch và tiến độ tập luyện", level=3)
    add_body(doc, "Khách hàng chọn HLV và khung giờ phù hợp để tạo Booking. Service kiểm tra dữ liệu trước khi lưu nhằm hạn chế trùng lịch. WorkoutProgress ghi nhận các chỉ số và kết quả tập theo thời gian, giúp khách hàng và HLV đánh giá mức độ tiến bộ.")
    doc.add_heading("2.5.4. Thanh toán VNPay và QR mô phỏng", level=3)
    add_body(doc, "Luồng thanh toán chính tạo tham số giao dịch, chuyển người dùng tới cổng VNPay và tiếp nhận kết quả trả về. Hệ thống kiểm tra tính hợp lệ của chữ ký, mã phản hồi và trạng thái giao dịch trước khi ghi nhận thành công. Mọi nhánh lỗi cần trả về thông báo thân thiện thay vì phát sinh NullReferenceException.")
    add_numbered(doc, [
        "Khách chọn gói tập và tạo yêu cầu thanh toán.",
        "PaymentService tạo bản ghi chờ xử lý và đường dẫn thanh toán.",
        "Người dùng thanh toán trên VNPay hoặc quét QR mô phỏng bằng điện thoại.",
        "Callback/return được xác minh; trạng thái Payment được cập nhật một lần.",
        "Gói hội viên chỉ được kích hoạt hoặc gia hạn khi giao dịch hợp lệ."
    ])
    doc.add_heading("2.5.5. Đăng ký khuôn mặt và điểm danh", level=3)
    add_body(doc, "FaceProfile lưu thông tin mẫu khuôn mặt của tài khoản. Giao diện quản trị chia danh sách thành hai nhóm HLV và khách hàng. Khi điểm danh, FaceAttendanceService không chỉ đối sánh hồ sơ mà còn kiểm tra vai trò, trạng thái tài khoản và hiệu lực hội viên. Cơ chế này ngăn người đã hết hạn hoặc bị hủy tiếp tục sử dụng quyền vào phòng tập.")
    doc.add_heading("2.5.6. Trợ lý AI", level=3)
    add_body(doc, "Trợ lý AI được trình bày dưới dạng hộp chat nhỏ và dùng chung trên các trang thông qua layout. Câu hỏi của người dùng được truy xuất trong kho FAQ/knowledge base; ngữ cảnh phù hợp được đưa vào mô hình Qwen đã tinh chỉnh. Kết quả được đánh giá độ tin cậy và chuyển sang Gemini khi mô hình cục bộ không đáp ứng. Phiên chat, lịch sử và bản tóm tắt được lưu để duy trì ngữ cảnh.")
    add_table(doc, ["Bước", "Xử lý"], [
        ("1", "Nhận câu hỏi và xác định phiên hội thoại"),
        ("2", "Truy xuất các đoạn tri thức liên quan"),
        ("3", "Sinh câu trả lời bằng Qwen 2.5/LoRA"),
        ("4", "Đánh giá độ tin cậy và dùng Gemini dự phòng khi cần"),
        ("5", "Lưu lịch sử, trả kết quả về hộp chat")
    ], [2, 13])
    doc.add_heading("2.6. Thiết kế giao diện", level=2)
    add_body(doc, "Giao diện được xây dựng bằng Razor View và Bootstrap 5, ưu tiên tính nhất quán giữa các màn hình quản trị. Thanh điều hướng hiển thị chức năng theo vai trò. Danh sách sử dụng bảng, bộ lọc và nút hành động có màu sắc thống nhất; biểu mẫu có validation; hộp chat AI cố định ở góc màn hình nhưng không che nội dung chính. Trang thanh toán mô phỏng sử dụng bố cục gần với VNPay QR để người dùng dễ nhận biết trạng thái và thao tác quét mã.")

    doc.add_heading("2.7. Quy trình nghiệp vụ", level=2)
    add_body(doc, "Phần này mô tả các luồng nghiệp vụ trọng tâm dưới dạng tuần tự. Khi hoàn thiện báo cáo, nhóm có thể thay các bảng bước bằng sơ đồ BPMN hoặc activity diagram nhưng cần giữ nguyên tác nhân, điều kiện và kết quả đầu ra.")
    add_workflow(doc, "2.7.1. Quy trình đăng ký và kích hoạt hội viên", "Khách hàng, hệ thống và quản trị viên", [
        "Khách hàng đăng ký tài khoản và cung cấp thông tin hồ sơ.",
        "Hệ thống kiểm tra email, dữ liệu bắt buộc và tạo tài khoản với vai trò Member.",
        "Khách hàng chọn gói tập phù hợp và tạo yêu cầu thanh toán.",
        "Hệ thống ghi nhận giao dịch ở trạng thái chờ xử lý.",
        "Sau khi giao dịch được xác minh thành công, hệ thống tạo hoặc kích hoạt Membership.",
        "Khách hàng có thể đăng ký khuôn mặt và sử dụng quyền điểm danh trong thời hạn gói."
    ], "Tài khoản khách hàng có gói hội viên hợp lệ và được phép sử dụng các dịch vụ tương ứng.")
    add_workflow(doc, "2.7.2. Quy trình gia hạn hoặc hủy hội viên", "Quản trị viên và hệ thống", [
        "Admin tìm kiếm khách hàng trong màn hình quản lý.",
        "Hệ thống hiển thị trạng thái gói, ngày bắt đầu và ngày hết hạn.",
        "Nếu khách tiếp tục sử dụng, Admin chọn gia hạn và xác nhận gói/thời gian mới.",
        "Nếu khách dừng sử dụng, Admin chọn hủy và xác nhận thao tác.",
        "Service cập nhật trạng thái hội viên và ghi nhận kết quả.",
        "Khi khách quét khuôn mặt, hệ thống kiểm tra lại trạng thái trước khi cho phép điểm danh."
    ], "Khách được gia hạn tiếp tục sử dụng; khách bị hủy hoặc hết hạn không thể điểm danh.")
    add_workflow(doc, "2.7.3. Quy trình đặt lịch với huấn luyện viên", "Khách hàng, huấn luyện viên và hệ thống", [
        "Khách hàng xem danh sách HLV và lịch khả dụng.",
        "Khách chọn HLV, ngày giờ và gửi yêu cầu đặt lịch.",
        "BookingService kiểm tra người dùng, khung giờ và khả năng trùng lịch.",
        "Hệ thống tạo Booking hợp lệ và cập nhật danh sách lịch của hai bên.",
        "HLV xem buổi tập trên cổng HLV và thực hiện buổi hướng dẫn.",
        "Sau buổi tập, tiến độ hoặc trạng thái lịch được cập nhật."
    ], "Buổi tập được quản lý tập trung và hạn chế xung đột lịch.")
    add_workflow(doc, "2.7.4. Quy trình thanh toán VNPay/QR", "Khách hàng, hệ thống và cổng thanh toán", [
        "Khách chọn gói tập và phương thức thanh toán.",
        "PaymentService tạo mã giao dịch và dữ liệu thanh toán.",
        "Hệ thống chuyển khách đến VNPay hoặc hiển thị QR mô phỏng trong môi trường demo.",
        "Khách hoàn tất hoặc hủy giao dịch trên thiết bị thanh toán.",
        "Hệ thống nhận kết quả, kiểm tra chữ ký, mã phản hồi và tính hợp lệ của giao dịch.",
        "Payment được cập nhật thành công/thất bại; Membership chỉ thay đổi khi kết quả hợp lệ."
    ], "Trạng thái thanh toán và quyền hội viên được đồng bộ, có thể truy vết.")
    add_workflow(doc, "2.7.5. Quy trình điểm danh bằng khuôn mặt", "Khách hàng/HLV và hệ thống", [
        "Người dùng mở chức năng điểm danh và cho phép trình duyệt sử dụng camera.",
        "Hệ thống nhận ảnh khuôn mặt và tìm FaceProfile tương ứng.",
        "Service xác định vai trò và kiểm tra trạng thái tài khoản.",
        "Với khách hàng, hệ thống kiểm tra thêm hiệu lực và trạng thái Membership.",
        "Nếu tất cả điều kiện hợp lệ, lượt điểm danh được chấp nhận; ngược lại trả về lý do từ chối."
    ], "Chỉ người dùng hợp lệ, còn quyền sử dụng mới có thể điểm danh.")
    add_workflow(doc, "2.7.6. Quy trình tư vấn bằng trợ lý AI", "Người dùng, kho tri thức, Qwen và Gemini", [
        "Người dùng mở hộp chat nhỏ và nhập câu hỏi.",
        "Hệ thống xác định phiên chat và truy xuất nội dung liên quan trong kho tri thức.",
        "Câu hỏi cùng ngữ cảnh được gửi tới mô hình Qwen đã tinh chỉnh.",
        "Hệ thống đánh giá phản hồi; nếu độ tin cậy thấp hoặc dịch vụ cục bộ lỗi thì gọi Gemini dự phòng.",
        "Câu trả lời được hiển thị trong hộp chat và lưu vào lịch sử hội thoại."
    ], "Người dùng nhận được câu trả lời có ngữ cảnh, đồng thời hệ thống duy trì lịch sử phiên chat.")

    doc.add_heading("CHƯƠNG 3. KẾT QUẢ THỰC NGHIỆM", level=1)
    doc.add_heading("3.1. Giới thiệu sản phẩm qua giao diện", level=2)
    add_body(doc, "Các hình dưới đây là vị trí dành cho ảnh chụp sản phẩm. Khi chèn ảnh thật, nên dùng ảnh có độ phân giải tối thiểu 1366 × 768 pixel, cắt bỏ vùng trình duyệt không cần thiết và che thông tin nhạy cảm. Mỗi ảnh cần được căn giữa, giữ đúng tỷ lệ và đặt chú thích ngay bên dưới.")
    add_image_placeholder(doc, "Hình 3.1. Trang chủ của hệ thống", "Ảnh trang chủ và thanh điều hướng", "Hình ảnh giới thiệu tổng quan thương hiệu phòng gym, các dịch vụ nổi bật và đường dẫn tới đăng nhập, đăng ký hoặc gói tập.")
    add_image_placeholder(doc, "Hình 3.2. Màn hình đăng nhập và phân quyền", "Ảnh biểu mẫu đăng nhập", "Màn hình tiếp nhận tài khoản và mật khẩu; sau khi xác thực, người dùng được điều hướng tới khu vực phù hợp với vai trò Admin, Trainer hoặc Member.")
    add_image_placeholder(doc, "Hình 3.3. Dashboard quản trị", "Ảnh dashboard với các thẻ thống kê", "Dashboard cung cấp góc nhìn tổng hợp về khách hàng, HLV, gói tập, doanh thu và các hoạt động gần đây.")
    add_image_placeholder(doc, "Hình 3.4. Quản lý khách hàng", "Ảnh danh sách khách hàng", "Màn hình quản lý khách hàng được đồng bộ với giao diện quản lý HLV, hỗ trợ tìm kiếm và các thao tác thêm, sửa, xóa, gia hạn hoặc hủy hội viên.")
    add_image_placeholder(doc, "Hình 3.5. Quản lý huấn luyện viên", "Ảnh danh sách và hồ sơ HLV", "Màn hình thể hiện thông tin chuyên môn, trạng thái hoạt động và các thao tác quản trị đối với huấn luyện viên.")
    add_image_placeholder(doc, "Hình 3.6. Đăng ký khuôn mặt", "Ảnh giao diện camera và hai nhóm đối tượng", "Giao diện đăng ký khuôn mặt phân tách khách hàng và HLV, giúp Admin chọn đúng tài khoản trước khi thu nhận mẫu.")
    add_image_placeholder(doc, "Hình 3.7. Điểm danh bằng khuôn mặt", "Ảnh camera và kết quả điểm danh", "Hệ thống hiển thị kết quả nhận diện và lý do từ chối nếu khách hàng hết hạn, bị hủy hoặc chưa đăng ký khuôn mặt.")
    add_image_placeholder(doc, "Hình 3.8. Thanh toán VNPay QR", "Ảnh trang QR và trạng thái giao dịch", "Trang thanh toán hiển thị mã QR, thông tin đơn hàng và kết quả thành công hoặc thất bại sau khi xác nhận bằng điện thoại.")
    add_image_placeholder(doc, "Hình 3.9. Trợ lý AI dạng hộp chat nhỏ", "Ảnh widget chat trên một trang nghiệp vụ", "Hộp chat được đặt cố định trên layout chung, cho phép người dùng hỏi đáp mà không rời khỏi màn hình đang thao tác.")
    add_image_placeholder(doc, "Hình 3.10. Cổng huấn luyện viên", "Ảnh lịch và danh sách học viên của HLV", "Cổng HLV tập trung lịch làm việc, lịch đã đặt, học viên và các nghiệp vụ chuyên môn được phân quyền.")
    doc.add_heading("3.2. Môi trường triển khai và dữ liệu mẫu", level=2)
    add_body(doc, "Ứng dụng được biên dịch trên .NET 8 và chạy với SQL Server. Khi khởi động, SeedData tạo ba vai trò Admin, Trainer và Member; tài khoản quản trị riêng; bốn gói tập; bảy HLV mẫu và sáu khách hàng mẫu nếu dữ liệu chưa tồn tại. Việc seed có điều kiện giúp môi trường trình diễn có dữ liệu ban đầu nhưng không chèn trùng khi khởi động lại.")
    add_table(doc, ["Chỉ số mã nguồn", "Kết quả ghi nhận"], [
        ("Controller nghiệp vụ", "17 controller"),
        ("Razor View", "67 view"),
        ("DbSet nghiệp vụ", "15 DbSet ngoài các bảng Identity"),
        ("Migration trong Data/Migrations", "8 migration"),
        ("Vai trò", "Admin, Trainer, Member"),
        ("Gói tập mẫu", "4 gói"),
        ("HLV/khách mẫu", "7 HLV và 6 khách hàng")
    ], [7, 8])
    doc.add_heading("3.3. Kết quả theo kịch bản chức năng", level=2)
    add_table(doc, ["Mã", "Kịch bản", "Kết quả mong đợi", "Đánh giá"], [
        ("TC01", "Đăng nhập đúng vai trò", "Điều hướng và menu đúng quyền", "Đạt"),
        ("TC02", "Khách truy cập Dashboard admin", "Từ chối truy cập", "Đạt"),
        ("TC03", "Admin thêm/sửa khách hàng", "Dữ liệu cập nhật và validation hoạt động", "Đạt"),
        ("TC04", "Gia hạn hội viên hết hạn", "Tạo/cập nhật thời hạn hợp lệ", "Đạt"),
        ("TC05", "Hủy hội viên rồi quét mặt", "Không cho phép điểm danh", "Đạt"),
        ("TC06", "Đặt lịch với HLV", "Booking được lưu khi lịch hợp lệ", "Đạt"),
        ("TC07", "Thanh toán thiếu dữ liệu cũ", "Hiển thị lỗi an toàn, không NullReferenceException", "Đạt"),
        ("TC08", "Callback VNPay sai chữ ký", "Không xác nhận thanh toán", "Đạt"),
        ("TC09", "Quét QR mô phỏng", "Web nhận trạng thái thành công/thất bại", "Đạt"),
        ("TC10", "Mở trợ lý AI ở các trang", "Hộp chat nhỏ hiển thị qua layout", "Đạt")
    ], [1.2, 4.2, 6.3, 2])
    doc.add_heading("3.4. Kiểm thử tự động", level=2)
    add_body(doc, "Dự án sử dụng MSTest và Moq để kiểm thử Service, Repository và Controller. Các nhóm kiểm thử hiện có tập trung vào Booking, Membership, MembershipRenewal và Payment. Kết quả chạy gần nhất của bộ kiểm thử dự án ghi nhận 44/44 ca kiểm thử vượt qua. Việc kiểm thử thanh toán bao gồm các trường hợp dữ liệu thiếu, kết quả thành công/thất bại và bảo vệ logic cập nhật trạng thái.")
    doc.add_heading("3.5. Đánh giá kết quả", level=2)
    add_body(doc, "Hệ thống đã hình thành đầy đủ luồng nghiệp vụ chính của một phòng gym: từ tài khoản, gói tập và khách hàng đến HLV, đặt lịch, điểm danh, thanh toán và hỗ trợ AI. Kiến trúc phân lớp giúp các chức năng mới như quản lý khách hàng và QR mô phỏng được bổ sung mà không thay đổi nền tảng công nghệ. Giao diện quản trị đã được đồng bộ và quyền truy cập được tách theo vai trò.")
    add_body(doc, "Một số kết quả phụ thuộc môi trường bên ngoài. Thanh toán VNPay thực tế cần bộ thông tin merchant/sandbox hợp lệ và callback có thể truy cập từ Internet. Gemini cần API key hợp lệ; Qwen cục bộ cần máy chủ mô hình đang chạy. Nhận diện khuôn mặt trên trình duyệt phụ thuộc quyền camera, ánh sáng và chất lượng ảnh đăng ký. Vì vậy các kịch bản này cần được kiểm thử tích hợp thêm trên môi trường triển khai chính thức.")
    doc.add_heading("3.6. Hạn chế", level=2)
    add_bullets(doc, [
        "Chưa có môi trường CI/CD và bộ kiểm thử giao diện tự động hoàn chỉnh.",
        "QR mô phỏng chỉ phục vụ demo, không thay thế xác nhận có chữ ký từ cổng thanh toán thật.",
        "Độ chính xác nhận diện khuôn mặt cần được đánh giá trên bộ dữ liệu đa dạng về góc nhìn và ánh sáng.",
        "Trợ lý AI có thể tạo câu trả lời chưa chính xác; nội dung sức khỏe cần cảnh báo và không thay thế tư vấn y khoa.",
        "Báo cáo vận hành và cảnh báo hội viên sắp hết hạn còn có thể mở rộng thêm."
    ])

    doc.add_heading("CHƯƠNG 4. KẾT LUẬN", level=1)
    doc.add_heading("4.1. Những kết quả đã thực hiện", level=2)
    add_body(doc, "Đồ án đã xây dựng được một hệ thống quản lý phòng gym trên nền tảng ASP.NET Core MVC 8 với cấu trúc rõ ràng và khả năng mở rộng. Hệ thống quản lý tập trung người dùng, khách hàng, HLV, gói tập, hội viên, lịch, đặt lịch, tiến độ, điểm danh và thanh toán. ASP.NET Identity đảm bảo xác thực và phân quyền; Entity Framework Core quản lý dữ liệu thông qua migration; các quy tắc nghiệp vụ được đặt tại Service và truy cập dữ liệu qua Repository.")
    add_body(doc, "Các điểm nổi bật của sản phẩm gồm quản lý vòng đời hội viên với gia hạn/hủy, chặn điểm danh khi hết quyền; đăng ký khuôn mặt tách riêng khách hàng và HLV; luồng thanh toán VNPay có kiểm tra dữ liệu và chữ ký; QR mô phỏng phục vụ trình diễn; trợ lý AI dạng hộp chat nhỏ xuất hiện thống nhất trên các trang. Bộ kiểm thử tự động hiện tại đạt 44/44 ca.")
    doc.add_heading("4.2. Hướng phát triển tiếp theo", level=2)
    add_bullets(doc, [
        "Bổ sung thông báo tự động qua email/SMS cho hội viên sắp hết hạn, lịch tập sắp tới và giao dịch thất bại.",
        "Xây dựng lịch sử thay đổi (audit log) cho thao tác thêm, sửa, hủy và gia hạn của Admin.",
        "Thay thao tác xóa cứng bằng lưu trữ mềm đối với dữ liệu đã phát sinh giao dịch để bảo toàn khả năng đối soát.",
        "Thêm danh sách đen/tạm khóa, lý do hủy và quy trình khôi phục hội viên có phê duyệt.",
        "Mở rộng dashboard về doanh thu, tỷ lệ gia hạn, tần suất đến tập và hiệu suất HLV.",
        "Triển khai hàng đợi và webhook idempotent cho thanh toán; bổ sung đối soát giao dịch định kỳ.",
        "Nâng cấp nhận diện khuôn mặt với kiểm tra sống (liveness detection), mã hóa mẫu sinh trắc học và chính sách lưu giữ dữ liệu.",
        "Đánh giá trợ lý AI bằng bộ câu hỏi chuẩn, bổ sung trích dẫn nguồn và cơ chế chuyển tiếp chuyên gia khi độ tin cậy thấp.",
        "Thiết lập CI/CD, kiểm thử tích hợp, kiểm thử bảo mật và giám sát lỗi trên môi trường production."
    ])

    doc.add_heading("TÀI LIỆU THAM KHẢO", level=1)
    refs = [
        "[1] Microsoft, ASP.NET Core documentation, https://learn.microsoft.com/aspnet/core/.",
        "[2] Microsoft, Entity Framework Core documentation, https://learn.microsoft.com/ef/core/.",
        "[3] Microsoft, ASP.NET Core Identity documentation, https://learn.microsoft.com/aspnet/core/security/authentication/identity.",
        "[4] Microsoft, SQL Server documentation, https://learn.microsoft.com/sql/sql-server/.",
        "[5] Bootstrap Team, Bootstrap 5 documentation, https://getbootstrap.com/docs/5.3/.",
        "[6] VNPay, Tài liệu tích hợp cổng thanh toán VNPay, https://sandbox.vnpayment.vn/apis/.",
        "[7] Google, Gemini API documentation, https://ai.google.dev/gemini-api/docs.",
        "[8] Qwen Team, Qwen2.5 technical resources, https://qwenlm.github.io/.",
        "[9] Edward J. Hu et al., LoRA: Low-Rank Adaptation of Large Language Models, ICLR 2022.",
        "[10] Patrick Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, NeurIPS 2020."
    ]
    for ref in refs:
        p = doc.add_paragraph(ref)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.hanging_indent = Cm(0.8)
        p.paragraph_format.space_after = Pt(6)

    doc.add_heading("PHỤ LỤC", level=1)
    doc.add_heading("Phụ lục A. Hướng dẫn cài đặt và chạy", level=2)
    add_numbered(doc, [
        "Cài đặt .NET 8 SDK và SQL Server 2022; tạo cơ sở dữ liệu hoặc cấu hình quyền tạo cơ sở dữ liệu.",
        "Cập nhật ConnectionStrings:DefaultConnection trong appsettings.Development.json hoặc User Secrets.",
        "Cấu hình khóa Gemini bằng User Secrets; không ghi khóa trực tiếp vào repository.",
        "Cấu hình thông tin VNPay sandbox nếu kiểm thử thanh toán thật.",
        "Chạy dotnet restore, dotnet ef database update và dotnet run tại thư mục dự án.",
        "Truy cập địa chỉ ứng dụng được hiển thị trong terminal và đăng nhập bằng tài khoản demo do quản trị viên cấp."
    ])
    doc.add_heading("Phụ lục B. Phân công nhóm", level=2)
    add_table(doc, ["Thành viên", "Nhiệm vụ chính"], [
        ("Phi", "Frontend, Dashboard, AI, tích hợp cuối"),
        ("Quang Trung", "Xác thực, hội viên, HLV, thanh toán"),
        ("Kiệt", "Cơ sở dữ liệu, đặt lịch, tiến độ, thống kê"),
        ("Văn Quang", "Tập dữ liệu, kho tri thức, tài liệu"),
        ("Hoàng Long", "Kiểm thử, hướng dẫn sử dụng, QA")
    ], [4, 11])
    doc.add_heading("Phụ lục C. Checklist nghiệm thu", level=2)
    add_bullets(doc, [
        "Ứng dụng biên dịch thành công trên .NET 8.",
        "Migration áp dụng thành công trên SQL Server.",
        "Kiểm tra quyền truy cập cho cả ba vai trò.",
        "Kiểm tra vòng đời hội viên: tạo, sửa, gia hạn, hủy và chặn điểm danh.",
        "Kiểm tra callback VNPay hợp lệ/không hợp lệ và khả năng chống cập nhật lặp.",
        "Kiểm tra hộp chat AI trên các layout và trường hợp dịch vụ ngoài không khả dụng.",
        "Chạy toàn bộ kiểm thử tự động và lưu kết quả nghiệm thu."
    ])

    settings = doc.settings.element
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    settings.append(update_fields)

    core = doc.core_properties
    core.title = "Báo cáo đồ án - Hệ thống quản lý phòng Gym"
    core.subject = "ASP.NET Core MVC, VNPay, nhận diện khuôn mặt và trợ lý AI"
    core.author = "Nhóm sinh viên Gym Management System"
    core.keywords = "Gym, ASP.NET Core, VNPay, AI, Face Recognition"
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
