# KỊCH BẢN THUYẾT TRÌNH TOÀN BỘ DỰ ÁN

**Đề tài:** Xây dựng hệ thống quản lý phòng Gym tích hợp nhận diện khuôn mặt, thanh toán VNPay và trợ lý AI  
**Thời lượng đề xuất:** 18–22 phút, chưa bao gồm phần hỏi đáp  
**Slide sử dụng:** `Slide_thuyet_trinh_Gym_Management_System.pptx`

## 1. Phân công thuyết trình

| Thành viên | Slide | Nội dung | Thời lượng |
|---|---:|---|---:|
| Phan Anh | 1–5, 8 và nửa sau Slide 9 | Mở đầu, bài toán, xác thực, hội viên, HLV và nghiệp vụ chấm công khuôn mặt | 7 phút |
| Minh Hoàng | 6–7, nửa đầu Slide 9, 15–17 | Kiến trúc, dữ liệu, đặt lịch, kỹ thuật nhận diện, kiểm thử và hướng phát triển | 7 phút |
| Quang Anh | 10–14, 18 | VNPay, trợ lý AI, demo giao diện và kết luận | 7 phút |

> Nếu chỉ có một người thuyết trình, giữ nguyên toàn bộ nội dung bên dưới và bỏ các câu bàn giao giữa thành viên.

---

## Slide 1 — Trang bìa

**Thời lượng:** 40–50 giây  
**Người trình bày:** Phan Anh

**Lời nói:**

“Kính chào thầy cô và các bạn. Nhóm em xin trình bày đồ án chuyên ngành với đề tài **Xây dựng hệ thống quản lý phòng Gym tích hợp nhận diện khuôn mặt, thanh toán VNPay và trợ lý AI**.

Nhóm thực hiện gồm ba thành viên Phan Anh, Minh Hoàng và Quang Anh.

Mục tiêu của nhóm không chỉ là xây dựng một trang web quản lý thông thường, mà là số hóa toàn bộ quá trình vận hành phòng gym, từ quản lý khách hàng, huấn luyện viên, gói tập, đặt lịch, thanh toán đến điểm danh và tư vấn tập luyện bằng AI.”

**Chuyển ý:**

“Trước tiên, em xin trình bày ngắn gọn cấu trúc của phần báo cáo.”

---

## Slide 2 — Nội dung trình bày

**Thời lượng:** 25–35 giây  
**Người trình bày:** Phan Anh

**Lời nói:**

“Nội dung thuyết trình gồm sáu phần chính.

Thứ nhất là bài toán và mục tiêu của đề tài. Thứ hai là giải pháp kiến trúc và công nghệ. Thứ ba là các quy trình nghiệp vụ trọng tâm. Tiếp theo, nhóm sẽ giới thiệu giao diện và demo sản phẩm. Cuối cùng là kết quả kiểm thử, những nội dung đã hoàn thành, hạn chế và hướng phát triển.”

**Chuyển ý:**

“Để thấy được lý do hình thành hệ thống, chúng ta bắt đầu từ những khó khăn trong vận hành phòng gym hiện nay.”

---

## Slide 3 — Bài toán đặt ra

**Thời lượng:** 60–75 giây  
**Người trình bày:** Phan Anh

**Lời nói:**

“Qua quá trình phân tích, nhóm xác định bốn vấn đề chính.

Thứ nhất, dữ liệu thường bị phân tán. Thông tin khách hàng, gói tập, lịch huấn luyện và giao dịch có thể được lưu ở nhiều file hoặc nhiều sổ khác nhau. Điều này gây khó khăn khi tra cứu và tổng hợp báo cáo.

Thứ hai, phòng gym khó kiểm soát chính xác thời hạn hội viên. Nếu nhân viên kiểm tra thủ công, khách đã hết hạn hoặc đã hủy vẫn có thể tiếp tục sử dụng dịch vụ.

Thứ ba là xung đột lịch. Khi đặt lịch với huấn luyện viên bằng tin nhắn hoặc ghi chép thủ công, hai khách có thể đăng ký cùng một khung giờ.

Cuối cùng, trải nghiệm khách hàng còn rời rạc. Người dùng mong muốn có thể đăng ký gói, thanh toán, đặt lịch, điểm danh và hỏi đáp trên cùng một nền tảng.

Do đó, yêu cầu trọng tâm là xây dựng một hệ thống quản lý tập trung, kiểm soát đúng quyền sử dụng và có khả năng truy vết dữ liệu.”

**Điểm cần nhấn:** “Khách bị hủy hoặc hết hạn sẽ không thể điểm danh bằng khuôn mặt.”

---

## Slide 4 — Mục tiêu và phạm vi

**Thời lượng:** 60 giây  
**Người trình bày:** Phan Anh

**Lời nói:**

“Từ bài toán trên, nhóm đặt ra bốn mục tiêu.

Một là tập trung hóa dữ liệu và các quy trình vận hành. Hai là phân quyền rõ ràng. Ba là nâng cao trải nghiệm bằng thanh toán QR, điểm danh khuôn mặt và trợ lý AI. Bốn là xây dựng kiến trúc có thể kiểm thử, bảo trì và mở rộng.

Hệ thống có ba vai trò chính.

**Admin** quản lý toàn bộ hệ thống, bao gồm khách hàng, huấn luyện viên, gói tập, lịch, điểm danh và thanh toán.

**Trainer**, tức huấn luyện viên, sử dụng cổng riêng để theo dõi lịch làm việc, học viên và các nghiệp vụ chuyên môn.

**Member**, tức khách hàng, có thể quản lý hồ sơ, mua hoặc gia hạn gói tập, đặt lịch, theo dõi tiến độ, điểm danh và sử dụng trợ lý AI.

Phạm vi sản phẩm là một ứng dụng web responsive, sử dụng SQL Server, tích hợp VNPay, camera trình duyệt và dịch vụ AI.”

---

## Slide 5 — Bản đồ chức năng

**Thời lượng:** 70–80 giây  
**Người trình bày:** Phan Anh

**Lời nói:**

“Hệ thống được chia thành tám nhóm chức năng chính.

Nhóm thứ nhất là người dùng, đảm nhiệm đăng ký, đăng nhập và phân quyền.

Nhóm thứ hai là hội viên, bao gồm gói tập, đăng ký, gia hạn và hủy.

Nhóm thứ ba là huấn luyện viên, quản lý hồ sơ chuyên môn và lịch làm việc.

Tiếp theo là đặt lịch và theo dõi tiến độ tập luyện.

Phân hệ thanh toán hỗ trợ VNPay và QR dùng trong môi trường trình diễn.

Phân hệ khuôn mặt hỗ trợ đăng ký mẫu và điểm danh, đồng thời kiểm tra quyền hội viên.

Trợ lý AI sử dụng kho tri thức để hỗ trợ hỏi đáp về tập luyện.

Cuối cùng, Dashboard giúp Admin theo dõi các số liệu tổng quan.

Các phân hệ không hoạt động tách rời mà liên kết với nhau. Ví dụ, kết quả thanh toán có thể kích hoạt gói hội viên; trạng thái hội viên lại quyết định khách có được điểm danh hay không.”

**Bàn giao:**

“Tiếp theo, bạn Minh Hoàng sẽ trình bày cách nhóm tổ chức kiến trúc và dữ liệu của hệ thống.”

---

## Slide 6 — Kiến trúc hệ thống

**Thời lượng:** 75–90 giây  
**Người trình bày:** Minh Hoàng và Phan Anh

**Phần 1 — Minh Hoàng trình bày đặt lịch và xử lý nhận diện:**

“Hệ thống được phát triển bằng ASP.NET Core MVC 8 và tuân theo kiến trúc phân lớp.

Ở tầng Presentation, Razor View hiển thị giao diện, ViewModel vận chuyển dữ liệu và Controller tiếp nhận yêu cầu từ người dùng.

Controller được giữ mỏng. Controller không truy cập trực tiếp cơ sở dữ liệu và không chứa quy tắc nghiệp vụ phức tạp. Sau khi kiểm tra dữ liệu đầu vào, Controller gọi Service tương ứng.

Tầng Business là các Service. Đây là nơi xử lý quy tắc như kiểm tra thời hạn hội viên, kiểm tra lịch trùng, cập nhật trạng thái thanh toán hoặc xác định người dùng có được điểm danh hay không.

Service gọi Repository để truy xuất dữ liệu. Repository làm việc với Entity Framework Core và ApplicationDbContext. Dữ liệu cuối cùng được lưu trên SQL Server 2022.

Các tích hợp như VNPay, máy chủ Qwen, Gemini API và camera trình duyệt được đặt ở ranh giới ngoài của hệ thống.

Kiến trúc này giúp giảm sự phụ thuộc giữa giao diện và dữ liệu, thuận lợi cho kiểm thử bằng mock và mở rộng từng phân hệ.”

**Nếu được hỏi vì sao không gọi DbContext trong Controller:**

“Nếu Controller gọi DbContext trực tiếp thì giao diện sẽ bị gắn chặt với dữ liệu, khó kiểm thử và quy tắc nghiệp vụ dễ bị lặp. Service và Repository giúp tách rõ trách nhiệm.”

---

## Slide 7 — Công nghệ và dữ liệu

**Thời lượng:** 70–80 giây  
**Người trình bày:** Minh Hoàng

**Lời nói:**

“Về công nghệ, backend và giao diện được xây dựng bằng ASP.NET Core MVC 8, Razor View và Bootstrap 5. Entity Framework Core 8 được sử dụng làm ORM, còn SQL Server 2022 là hệ quản trị cơ sở dữ liệu.

ASP.NET Identity đảm nhiệm xác thực, băm mật khẩu, cookie đăng nhập và phân quyền theo vai trò. Các chức năng quản trị được bảo vệ bằng thuộc tính Authorize dành riêng cho Admin. Cổng huấn luyện viên chỉ dành cho Trainer.

Hệ thống hiện có 15 DbSet nghiệp vụ bên cạnh các bảng Identity và 67 Razor View. Các nhóm dữ liệu chính gồm người dùng, hồ sơ, hội viên, gói tập, huấn luyện viên, lịch, đặt lịch, thanh toán, tiến độ tập, khuôn mặt và lịch sử trò chuyện AI.

Thay đổi cấu trúc dữ liệu được quản lý bằng EF Core Migration, giúp nhóm có thể tái tạo và nâng cấp cơ sở dữ liệu theo mã nguồn thay vì sửa thủ công.

Về kiểm thử, nhóm sử dụng MSTest, Moq và coverlet.”

**Bàn giao:**

“Sau phần kiến trúc, bạn Phan Anh sẽ trình bày quy trình quản lý hội viên.”

---

## Slide 8 — Quy trình hội viên

**Thời lượng:** 70–85 giây  
**Người trình bày:** Phan Anh

**Lời nói:**

“Quy trình hội viên bắt đầu khi khách đăng ký tài khoản. Hệ thống kiểm tra email và dữ liệu đầu vào, sau đó tạo tài khoản với vai trò Member.

Khách chọn gói tập và tạo yêu cầu thanh toán. Khi giao dịch được xác minh hợp lệ, hệ thống tạo hoặc kích hoạt Membership với ngày bắt đầu, ngày kết thúc và trạng thái tương ứng.

Trong thời hạn gói, khách được sử dụng các chức năng như đặt lịch và điểm danh.

Khi hội viên sắp hoặc đã hết hạn, Admin có hai hướng xử lý.

Nếu khách tiếp tục tập, Admin chọn gia hạn. Hệ thống cập nhật thời hạn và khôi phục quyền sử dụng.

Nếu khách không tiếp tục, Admin chọn hủy. Trạng thái bị hủy được Service kiểm tra trong quy trình điểm danh. Vì vậy, dù khách vẫn còn mẫu khuôn mặt trong hệ thống, việc nhận diện thành công cũng không đồng nghĩa với được vào phòng tập.

Đây là điểm khác biệt giữa nhận diện danh tính và kiểm tra quyền sử dụng dịch vụ.”

**Bàn giao:**

“Tiếp theo, xin mời bạn Minh Hoàng trình bày quy trình đặt lịch và điểm danh khuôn mặt.”

---

## Slide 9 — Đặt lịch và điểm danh khuôn mặt

**Thời lượng:** 70–85 giây  
**Người trình bày:** Minh Hoàng và Phan Anh

**Phần 1 — Minh Hoàng trình bày đặt lịch và xử lý nhận diện:**

“Đối với đặt lịch, khách hàng xem danh sách HLV và chọn khung giờ phù hợp. BookingService kiểm tra thông tin người dùng, HLV, thời gian và khả năng trùng lịch trước khi tạo Booking. Lịch sau đó được hiển thị cho cả khách hàng và huấn luyện viên.

Đối với khuôn mặt, hệ thống tách phần đăng ký thành hai nhóm: khách hàng và HLV. Việc này giúp Admin chọn đúng đối tượng và tránh đăng ký nhầm vai trò.

Khi chấm công hoặc điểm danh, trình duyệt mở camera và gửi dữ liệu nhận diện. Hệ thống tìm FaceProfile tương ứng rồi xác định đúng tài khoản và vai trò.”

**Chuyển lời trong cùng slide:**

“Tiếp theo, bạn Phan Anh sẽ trình bày phần kiểm tra quyền và kết quả chấm công.”

**Phần 2 — Phan Anh trình bày nghiệp vụ chấm công:**

“Sau khi nhận diện được người dùng, hệ thống kiểm tra trạng thái tài khoản.

Nếu là khách hàng, hệ thống kiểm tra thêm gói hội viên có đang hoạt động và còn hạn hay không. Chỉ khi nhận diện đúng người và còn quyền sử dụng thì lượt điểm danh mới được chấp nhận.

Nếu là huấn luyện viên, hệ thống ghi nhận chấm công theo tài khoản HLV và thời gian thực hiện. Dữ liệu này phục vụ theo dõi ngày làm việc và lịch sử chấm công.

Với cách xử lý này, hệ thống phân biệt rõ hai nghiệp vụ: khách hàng điểm danh để kiểm soát quyền vào phòng tập; huấn luyện viên chấm công để ghi nhận hoạt động làm việc. Khách hết hạn hoặc đã hủy không thể tiếp tục quét mặt để vào phòng tập.”

**Bàn giao:**

“Tiếp theo, xin mời bạn Quang Anh trình bày quy trình thanh toán VNPay và trợ lý AI.”

---

## Slide 10 — Quy trình thanh toán VNPay/QR

**Thời lượng:** 80–95 giây  
**Người trình bày:** Quang Anh

**Lời nói:**

“Quy trình thanh toán gồm năm bước.

Đầu tiên, khách chọn gói tập. Hệ thống tạo một bản ghi Payment ở trạng thái chờ và sinh mã giao dịch.

Tiếp theo, khách được chuyển đến VNPay hoặc nhận mã QR trong luồng demo. Khách có thể quét QR trên điện thoại để xác nhận kết quả thành công hoặc thất bại.

Khi hệ thống nhận kết quả trả về, PaymentController và PaymentService kiểm tra dữ liệu giao dịch. Với VNPay thật, chữ ký callback, mã phản hồi và trạng thái giao dịch phải hợp lệ trước khi cập nhật.

Gói hội viên chỉ được kích hoạt hoặc gia hạn sau khi thanh toán đã được xác nhận. Nhóm cũng xử lý trường hợp dữ liệu Payment cũ bị thiếu trường liên kết để không còn phát sinh NullReferenceException. Thay vì làm ứng dụng dừng, hệ thống trả về thông báo lỗi an toàn và ghi nhận trạng thái phù hợp.

Nhóm lưu ý QR mô phỏng chỉ phục vụ trình diễn quy trình. Khi triển khai thật, nguồn xác nhận cuối cùng phải là callback có chữ ký từ VNPay.”

**Bàn giao:**

“Tiếp theo, Quang Anh xin trình bày kiến trúc của trợ lý AI và phần demo sản phẩm.”

---

## Slide 11 — Trợ lý AI Fitness

**Thời lượng:** 90–110 giây  
**Người trình bày:** Quang Anh

**Lời nói:**

“Trợ lý AI được thiết kế dưới dạng một hộp chat nhỏ, xuất hiện thông qua layout chung nên người dùng có thể mở ở nhiều trang mà không rời khỏi tác vụ hiện tại.

Quy trình xử lý bắt đầu từ câu hỏi của người dùng. Hệ thống xác định phiên hội thoại và truy xuất những nội dung liên quan trong kho tri thức FAQ. Phần kiến thức phù hợp được đưa vào prompt cùng với câu hỏi và lịch sử cần thiết.

Mô hình chính là Qwen 2.5 được tinh chỉnh bằng LoRA. Sau khi mô hình sinh câu trả lời, hệ thống đánh giá kết quả. Nếu mô hình cục bộ không hoạt động hoặc độ tin cậy không đáp ứng, yêu cầu được chuyển sang Gemini làm cơ chế dự phòng.

Câu trả lời cuối cùng được hiển thị trong hộp chat. ChatSession, ChatHistory và ChatSummary được lưu để duy trì ngữ cảnh và hỗ trợ truy vết.

Về bảo mật, API key không được ghi trực tiếp trong mã nguồn mà được lưu bằng .NET User Secrets hoặc biến môi trường.

Về giới hạn, trợ lý AI chỉ hỗ trợ kiến thức tập luyện phổ thông, không thay thế bác sĩ hoặc chuyên gia y tế. Những câu hỏi có nguy cơ cao cần đưa ra cảnh báo phù hợp.”

**Bàn giao:**

“Tiếp theo, em xin giới thiệu giao diện thực tế của sản phẩm.”

---

## Slide 12 — Demo giao diện, nhóm màn hình 1

**Thời lượng:** 60–75 giây  
**Người trình bày:** Quang Anh

**Lời nói:**

“Đây là nhóm giao diện đầu tiên của sản phẩm.

Trang chủ giới thiệu dịch vụ và cung cấp đường dẫn tới các chức năng công khai. Thanh điều hướng được thay đổi theo trạng thái đăng nhập và vai trò.

Tại màn hình đăng nhập, người dùng nhập email và mật khẩu. ASP.NET Identity xác thực thông tin và tạo cookie đăng nhập. Sau đó hệ thống hiển thị các chức năng đúng với vai trò Admin, Trainer hoặc Member.

Dashboard quản trị tổng hợp các số liệu quan trọng để Admin có thể theo dõi hoạt động của phòng gym.

Màn hình quản lý khách hàng hỗ trợ tìm kiếm, thêm, sửa, xóa, gia hạn và hủy. Giao diện được đồng bộ với màn hình quản lý huấn luyện viên để người quản trị thao tác nhất quán.”

**Khi demo trực tiếp:**

1. Đăng nhập bằng tài khoản Admin.
2. Chỉ nhanh menu quản trị và Dashboard.
3. Mở quản lý khách hàng.
4. Tìm một khách còn hạn và một khách hết hạn.
5. Không thực hiện xóa dữ liệu thật nếu đang dùng cơ sở dữ liệu trình bày chung.

---

## Slide 13 — Demo giao diện, nhóm màn hình 2

**Thời lượng:** 60–75 giây  
**Người trình bày:** Quang Anh

**Lời nói:**

“Nhóm giao diện tiếp theo tập trung vào HLV và khuôn mặt.

Màn hình quản lý huấn luyện viên hiển thị họ tên, thông tin liên hệ, chuyên môn và trạng thái hoạt động. Admin có thể quản lý hồ sơ và lịch làm việc.

Ở chức năng đăng ký khuôn mặt, danh sách khách hàng và HLV được phân tách riêng. Admin chọn đúng tài khoản, bật camera và thu nhận mẫu khuôn mặt.

Tại màn hình điểm danh, hệ thống không chỉ hiển thị kết quả nhận diện mà còn kiểm tra trạng thái sử dụng. Nếu khách hết hạn, bị hủy hoặc chưa có FaceProfile, màn hình sẽ thông báo lý do từ chối.

Đây là cách hệ thống kết nối phân hệ nhận diện khuôn mặt với dữ liệu hội viên thay vì coi hai chức năng là độc lập.”

**Khi demo trực tiếp:**

1. Mở đăng ký khuôn mặt và chỉ rõ hai nhóm đối tượng.
2. Mở màn hình điểm danh.
3. Trình bày một ca hợp lệ.
4. Nếu có dữ liệu chuẩn bị sẵn, trình bày thêm một ca khách bị hủy hoặc hết hạn.

---

## Slide 14 — Demo giao diện, nhóm màn hình 3

**Thời lượng:** 60–75 giây  
**Người trình bày:** Quang Anh

**Lời nói:**

“Hai màn hình cuối minh họa thanh toán và khu vực huấn luyện viên.

Trang thanh toán QR hiển thị mã QR, thông tin giao dịch và trạng thái xử lý. Khi quét bằng điện thoại trong luồng mô phỏng, người dùng được chuyển tới trang xác nhận. Kết quả thành công hoặc thất bại sau đó được đồng bộ về trang web.

Cổng huấn luyện viên được bảo vệ bằng vai trò Trainer. HLV có thể xem lịch, danh sách học viên và các thông tin phục vụ công việc chuyên môn.

Ngoài các ảnh trên slide, trợ lý AI được hiển thị như một widget nhỏ ở góc màn hình trên layout chung. Người dùng có thể mở, thu nhỏ hoặc tiếp tục trao đổi mà không che toàn bộ nội dung trang.”

**Khi demo trực tiếp:**

1. Tạo giao dịch demo và mở QR.
2. Quét bằng điện thoại hoặc mở đường dẫn xác nhận.
3. Chọn một kết quả và quan sát trang web cập nhật.
4. Đăng nhập tài khoản Trainer để chỉ ra việc phân quyền khác với Admin.
5. Mở hộp chat AI trên một trang bất kỳ.

**Bàn giao:**

“Sau phần demo, xin mời bạn Minh Hoàng trình bày kết quả kiểm thử và đánh giá sản phẩm.”

---

## Slide 15 — Kiểm thử và kết quả

**Thời lượng:** 70–85 giây  
**Người trình bày:** Minh Hoàng

**Lời nói:**

“Để kiểm tra chất lượng, dự án sử dụng MSTest và Moq. Kết quả chạy gần nhất ghi nhận **44 trên 44 ca kiểm thử vượt qua**.

Các nhóm kiểm thử hiện tập trung vào Booking, Membership, MembershipRenewal và Payment. Đây là những phân hệ chứa nhiều quy tắc nghiệp vụ và ảnh hưởng trực tiếp đến quyền sử dụng của khách hàng.

Ngoài kiểm thử tự động, nhóm xây dựng các kịch bản nghiệp vụ thủ công như: người dùng không được truy cập chức năng ngoài vai trò; khách bị hủy không thể điểm danh; callback VNPay sai chữ ký không được xác nhận; Payment cũ thiếu dữ liệu không làm ứng dụng phát sinh lỗi null; và widget AI xuất hiện đúng trên layout.

Kết quả cho thấy các luồng trọng tâm hoạt động ổn định trong môi trường phát triển. Những nội dung phụ thuộc dịch vụ ngoài như VNPay thật, Gemini và camera vẫn cần kiểm thử tích hợp thêm trên môi trường triển khai chính thức.”

---

## Slide 16 — Kết quả đạt được

**Thời lượng:** 60–70 giây  
**Người trình bày:** Minh Hoàng

**Lời nói:**

“Sau quá trình thực hiện, nhóm đã đạt được bốn kết quả chính.

Thứ nhất, hệ thống bao phủ các nghiệp vụ cốt lõi, từ tài khoản, hội viên và huấn luyện viên đến lịch, thanh toán và điểm danh.

Thứ hai, kiến trúc được tổ chức rõ ràng theo Controller, Service và Repository, giúp giảm phụ thuộc và hỗ trợ kiểm thử.

Thứ ba, trải nghiệm được nâng cấp bằng thanh toán QR, khuôn mặt và trợ lý AI.

Thứ tư, quyền truy cập được kiểm soát bằng ASP.NET Identity và Authorize. Kết quả thanh toán được kiểm tra trước khi tác động tới Membership.

Như vậy, sản phẩm đã đáp ứng mục tiêu số hóa vận hành phòng gym và tạo được nền tảng kỹ thuật để tiếp tục phát triển thành hệ thống triển khai thực tế.”

---

## Slide 17 — Hạn chế và hướng phát triển

**Thời lượng:** 75–90 giây  
**Người trình bày:** Minh Hoàng

**Lời nói:**

“Bên cạnh kết quả đạt được, nhóm nhận thấy một số hạn chế.

QR mô phỏng hiện chỉ dùng cho demo và không thay thế giao dịch thật. Nhận diện khuôn mặt phụ thuộc thiết bị camera, ánh sáng và chất lượng ảnh. Dự án chưa có CI/CD và kiểm thử giao diện tự động đầy đủ. Trợ lý AI cũng cần được đánh giá định lượng và bổ sung trích dẫn nguồn.

Trong giai đoạn tiếp theo, nhóm đề xuất bổ sung cảnh báo hội viên sắp hết hạn và lịch tập; xây dựng audit log để biết ai đã sửa, gia hạn hoặc hủy dữ liệu; sử dụng soft delete thay cho xóa cứng đối với dữ liệu đã phát sinh giao dịch.

Với khuôn mặt, hệ thống có thể bổ sung liveness detection và mã hóa mẫu sinh trắc học. Với thanh toán, cần webhook có tính idempotent và quy trình đối soát. Với AI, cần bộ câu hỏi đánh giá chuẩn, trích dẫn nguồn và cơ chế chuyển sang chuyên gia khi độ tin cậy thấp.

Cuối cùng, nhóm hướng tới CI/CD, giám sát lỗi và kiểm thử bảo mật trước khi triển khai production.”

**Bàn giao:**

“Để kết thúc phần trình bày, xin mời bạn Quang Anh tổng kết lại đề tài.”

---

## Slide 18 — Kết luận và Q&A

**Thời lượng:** 40–50 giây  
**Người trình bày:** Quang Anh

**Lời nói:**

“Qua đồ án này, nhóm đã xây dựng được một nền tảng quản lý phòng gym tương đối đầy đủ, đồng bộ giữa dữ liệu khách hàng, huấn luyện viên, hội viên, lịch, thanh toán, điểm danh và trợ lý AI.

Giá trị quan trọng của hệ thống nằm ở việc các phân hệ được liên kết bằng quy tắc nghiệp vụ. Ví dụ, thanh toán hợp lệ mới kích hoạt hội viên; hội viên còn quyền mới được điểm danh; lịch được kiểm tra trước khi tạo; AI có kho tri thức và cơ chế dự phòng.

Nhóm em xin chân thành cảm ơn thầy cô và các bạn đã lắng nghe. Nhóm em xin tiếp nhận câu hỏi và ý kiến đóng góp.”

---

# 2. Kịch bản demo nhanh trong 4 phút

## Chuẩn bị trước khi demo

- Chạy ứng dụng và kiểm tra cơ sở dữ liệu trước giờ bảo vệ.
- Mở sẵn hai trình duyệt hoặc hai cửa sổ riêng: một Admin và một khách hàng/HLV.
- Chuẩn bị một hội viên còn hạn và một hội viên đã hủy hoặc hết hạn.
- Chuẩn bị sẵn một giao dịch QR ở trạng thái chờ.
- Kiểm tra camera và quyền truy cập camera.
- Kiểm tra máy chủ AI; nếu Qwen/Gemini không khả dụng, chuẩn bị ảnh hoặc video dự phòng.
- Không hiển thị API key, chuỗi kết nối hoặc mật khẩu thật trên màn hình.

## Trình tự demo

### Bước 1 — Phân quyền và Dashboard (30 giây)

“Đầu tiên, em đăng nhập bằng tài khoản Admin. Sau khi đăng nhập, hệ thống hiển thị khu vực quản trị và Dashboard. Những menu này không xuất hiện đối với khách hàng thông thường.”

### Bước 2 — Quản lý khách hàng (45 giây)

“Tại màn hình quản lý khách hàng, Admin có thể tìm kiếm và xem trạng thái gói. Với khách đã hết hạn, Admin có thể gia hạn. Nếu khách dừng sử dụng, Admin chọn hủy để thu hồi quyền điểm danh.”

### Bước 3 — Điểm danh khuôn mặt (45 giây)

“Em mở màn hình điểm danh. Hệ thống nhận diện danh tính, sau đó kiểm tra quyền hội viên. Khách còn hạn được chấp nhận. Với khách đã hủy, dù có mẫu khuôn mặt, hệ thống vẫn từ chối.”

### Bước 4 — Thanh toán QR (60 giây)

“Khách chọn gói và tạo giao dịch. Hệ thống hiển thị QR. Khi xác nhận trên điện thoại, trạng thái được gửi về web. Nếu thành công, hệ thống mới cập nhật quyền hội viên. Nếu thất bại, gói không được kích hoạt.”

### Bước 5 — Trợ lý AI (45 giây)

“Hộp chat AI xuất hiện ở góc màn hình. Em đặt một câu hỏi về lịch tập. Hệ thống truy xuất kho tri thức, gọi mô hình và trả lời ngay trong widget, đồng thời lưu lịch sử phiên chat.”

### Bước 6 — Chốt demo (15 giây)

“Như vậy, demo đã thể hiện chuỗi nghiệp vụ liên kết từ quản trị khách hàng, quyền hội viên, điểm danh, thanh toán đến hỗ trợ AI.”

---

# 3. Câu hỏi phản biện và trả lời gợi ý

## Câu 1. Điểm mới hoặc điểm nổi bật của đề tài là gì?

“Điểm nổi bật không nằm ở từng chức năng riêng lẻ mà ở sự liên kết giữa chúng. Trạng thái thanh toán tác động đến Membership; Membership tác động đến quyền điểm danh khuôn mặt; AI sử dụng kho tri thức và có mô hình dự phòng. Hệ thống quản lý được cả nghiệp vụ và quyền sử dụng thực tế.”

## Câu 2. Vì sao chọn ASP.NET Core MVC?

“ASP.NET Core MVC phù hợp với ứng dụng quản trị doanh nghiệp, hỗ trợ Dependency Injection, Identity, Entity Framework Core và phân tách theo mô hình MVC. Nền tảng có hiệu năng tốt, kiểm thử thuận lợi và tương thích tốt với SQL Server.”

## Câu 3. Vì sao cần Service và Repository?

“Service tập trung quy tắc nghiệp vụ, Repository đóng gói truy cập dữ liệu. Nhờ vậy Controller mỏng, logic không bị lặp, có thể mock dependency khi kiểm thử và dễ thay đổi cách lưu dữ liệu hơn.”

## Câu 4. Mật khẩu được lưu như thế nào?

“Mật khẩu không được lưu dạng văn bản thuần. ASP.NET Identity thực hiện hashing và quản lý thông tin xác thực. Hệ thống cũng cấu hình yêu cầu độ mạnh mật khẩu và khóa tạm thời sau nhiều lần đăng nhập sai.”

## Câu 5. Làm sao bảo đảm callback VNPay không bị giả mạo?

“Hệ thống kiểm tra chữ ký VNPay từ toàn bộ tham số callback bằng secret cấu hình của merchant. Chỉ khi chữ ký, mã phản hồi và thông tin giao dịch hợp lệ thì Payment mới được xác nhận và Membership mới được cập nhật.”

## Câu 6. QR mô phỏng khác VNPay thật như thế nào?

“QR mô phỏng phục vụ trình diễn trên mạng cục bộ, cho phép điện thoại chọn trạng thái thành công hoặc thất bại. VNPay thật yêu cầu merchant sandbox hoặc production, điều hướng qua cổng VNPay và xác minh callback có chữ ký. QR mô phỏng không được dùng làm bằng chứng thanh toán thực tế.”

## Câu 7. Tại sao khách nhận diện đúng khuôn mặt vẫn có thể bị từ chối?

“Nhận diện khuôn mặt chỉ xác định danh tính. Sau đó hệ thống còn kiểm tra trạng thái tài khoản và hiệu lực Membership. Đây là hai lớp kiểm tra khác nhau: đúng người và còn quyền sử dụng.”

## Câu 8. Dữ liệu khuôn mặt được bảo vệ ra sao?

“Phiên bản hiện tại quản lý FaceProfile và giới hạn chức năng theo quyền. Nếu triển khai thật, nhóm đề xuất mã hóa mẫu sinh trắc học, giới hạn thời gian lưu, ghi audit log, xin sự đồng ý của người dùng và bổ sung liveness detection. Không nên lưu ảnh gốc nếu không cần thiết.”

## Câu 9. Tại sao dùng Qwen và Gemini cùng lúc?

“Qwen là mô hình chính, có thể tinh chỉnh bằng LoRA và chạy cục bộ để kiểm soát dữ liệu cũng như chi phí. Gemini là cơ chế dự phòng khi mô hình cục bộ không khả dụng hoặc kết quả có độ tin cậy thấp. Cách tiếp cận này cân bằng khả năng kiểm soát và độ sẵn sàng.”

## Câu 10. RAG trong hệ thống hoạt động thế nào?

“Hệ thống truy xuất các FAQ hoặc đoạn kiến thức liên quan tới câu hỏi, sau đó đưa chúng vào ngữ cảnh của mô hình. Mục tiêu là giúp câu trả lời bám sát dữ liệu chuyên ngành của phòng gym thay vì chỉ dựa vào kiến thức tổng quát của mô hình.”

## Câu 11. Nếu Gemini hoặc Qwen bị lỗi thì sao?

“Hệ thống có timeout và xử lý lỗi ở lớp client. Nếu Qwen lỗi thì có thể chuyển sang Gemini. Nếu cả hai đều không khả dụng, giao diện cần trả về thông báo thân thiện và không làm ảnh hưởng các phân hệ quản lý khác.”

## Câu 12. Nhóm đã kiểm thử những gì?

“Nhóm có 44 ca kiểm thử tự động tập trung vào Booking, Membership, Renewal và Payment. Ngoài ra còn kiểm thử thủ công về phân quyền, điểm danh khi hết hạn, callback sai chữ ký, dữ liệu Payment cũ bị thiếu và việc hiển thị widget AI.”

## Câu 13. Vì sao vẫn chưa thể coi là sản phẩm production hoàn chỉnh?

“Sản phẩm đã đáp ứng phạm vi đồ án, nhưng production cần thêm CI/CD, audit log, giám sát, kiểm thử bảo mật, quản lý bí mật tập trung, đối soát VNPay, mã hóa dữ liệu sinh trắc học và đánh giá AI trên bộ dữ liệu chuẩn.”

## Câu 14. Nếu có thêm thời gian, nhóm ưu tiên chức năng nào?

“Nhóm ưu tiên audit log và soft delete, thông báo hội viên sắp hết hạn, webhook thanh toán có idempotency, liveness detection và kiểm thử tích hợp tự động. Đây là những nội dung ảnh hưởng trực tiếp tới độ tin cậy khi triển khai thật.”

## Câu 15. Nếu lượng người dùng tăng mạnh thì mở rộng thế nào?

“Có thể tách AI thành dịch vụ độc lập, sử dụng cache cho dữ liệu đọc nhiều, thêm hàng đợi cho tác vụ nền, tối ưu truy vấn và index SQL Server, triển khai nhiều instance ứng dụng sau load balancer và lưu session theo cơ chế dùng chung.”

---

# 4. Lưu ý khi trình bày

- Không đọc toàn bộ chữ trên slide; slide chỉ là điểm tựa, kịch bản mới là nội dung nói.
- Mỗi slide nên có một thông điệp chính và một câu chuyển ý.
- Khi nói đến một quy trình, chỉ tay theo chiều từ trái sang phải.
- Không dùng thuật ngữ kỹ thuật liên tục nếu chưa giải thích ngắn gọn.
- Không công khai API key, mật khẩu, chuỗi kết nối hoặc dữ liệu khuôn mặt thật.
- Nếu demo lỗi, chuyển ngay sang ảnh trong slide và tiếp tục trình bày quy trình.
- Khi bị hỏi ngoài phạm vi, nêu rõ phiên bản hiện tại, giới hạn và hướng xử lý thay vì đoán.
- Trước giờ bảo vệ, luyện ít nhất hai lần có bấm giờ và một lần giả lập demo bị lỗi.
