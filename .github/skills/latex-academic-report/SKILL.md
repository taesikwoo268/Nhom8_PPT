---
name: latex-academic-report
description: Use when drafting, editing, reviewing, or formatting this group's Vietnamese LaTeX academic report or thesis-style document. Apply consistent academic structure, formal Vietnamese prose, LaTeX conventions, citations, and evidence-based reporting.
---

# Báo cáo học thuật bằng LaTeX

Giúp nhóm viết và biên tập báo cáo tiếng Việt theo phong cách học thuật, nhất quán như một khóa luận tốt nghiệp. Ưu tiên mẫu và quy định của giảng viên/trường nếu đã có; không tự đặt yêu cầu về lề, cỡ chữ, giãn dòng, cách đánh số hoặc kiểu trích dẫn khi chưa được cung cấp.

## Nguyên tắc biên tập

- Dùng tiếng Việt trang trọng, rõ nghĩa, khách quan; định nghĩa thuật ngữ ở lần xuất hiện đầu tiên và dùng nhất quán về sau. Giữ nguyên tên riêng, tên thuật toán và ký hiệu chuẩn khi cần.
- Trình bày lập luận theo trình tự: vấn đề/mục tiêu, phương pháp hoặc căn cứ, kết quả, rồi nhận xét. Phân biệt rõ kết quả đo, kết quả lý thuyết, giả thiết và diễn giải.
- Tránh khẩu ngữ, lối viết quảng bá, câu quá dài, lặp ý và khẳng định tuyệt đối không có căn cứ. Không bịa số liệu, nguồn trích dẫn, thông số máy, kết quả chạy hay kết luận.
- Giữ nguyên ý nghĩa kỹ thuật và kết quả hiện có khi biên tập; nếu thiếu dữ liệu hoặc có mâu thuẫn, đánh dấu rõ điều cần xác nhận thay vì tự suy đoán.

## Bố cục khuyến nghị

Điều chỉnh theo yêu cầu của đề tài và mẫu được giao. Một báo cáo/khóa luận thường có:

1. Trang bìa và các trang đầu theo mẫu của đơn vị đào tạo.
2. Tóm tắt, lời cảm ơn (nếu cần), mục lục, danh mục hình/bảng/ký hiệu (khi phù hợp).
3. Mở đầu: lý do chọn đề tài, mục tiêu, phạm vi, phương pháp và bố cục báo cáo.
4. Cơ sở lý thuyết và công trình liên quan.
5. Phương pháp/mô hình và thiết kế thực nghiệm.
6. Kết quả, phân tích và thảo luận.
7. Kết luận, hạn chế và hướng phát triển.
8. Tài liệu tham khảo; phụ lục nếu có nội dung hỗ trợ.

Mỗi chương nên có tiêu đề mô tả đúng nội dung, các mục con có phân cấp hợp lý và đoạn dẫn/chuyển ý khi cần. Không tạo mục con chỉ để chứa một đoạn ngắn nếu cấu trúc không cần thiết.

## Quy ước LaTeX

- Trước khi sửa, kiểm tra cấu trúc dự án, lớp tài liệu, preamble, gói đã nạp, trình biên dịch và quy ước hiện hữu. Tái sử dụng macro, môi trường và cách tổ chức tài liệu; không tạo một hệ định dạng song song.
- Đặt cấu hình trình bày dùng chung trong preamble hoặc tệp cấu hình phù hợp; tránh định dạng thủ công lặp lại trong từng chương. Chỉ thêm gói khi cần và kiểm tra không xung đột với template.
- Tách chương/phần thành các tệp riêng khi phù hợp với cấu trúc sẵn có. Dùng `\label` và `\ref`/`\autoref` cho tham chiếu chéo; không gõ số chương, hình, bảng hoặc phương trình cố định vào nội dung.
- Dùng môi trường toán học cho công thức; thống nhất ký hiệu, chỉ số, vector, ma trận và đơn vị. Giải thích ký hiệu mới gần lần dùng đầu tiên.
- Mỗi hình và bảng cần số thứ tự, chú thích rõ nội dung, được nhắc đến trong phần văn bản và có nguồn nếu không phải sản phẩm của nhóm. Bảng nên có tiêu đề cột, đơn vị và độ chính xác phù hợp; hình cần nhãn trục/chú giải dễ đọc.
- Quản lý tài liệu tham khảo bằng quy trình hiện có của dự án (`BibTeX`, `biber` hoặc cách khác). Mọi trích dẫn trong nội dung phải khớp với nguồn có thật trong thư mục tài liệu tham khảo; không tạo thông tin thư mục giả.
- Dùng lệnh LaTeX chuyên dụng thay vì ký tự định dạng gõ tay khi phù hợp (`\%`, `\_`, `\&`, `\text{}`). Tránh chèn khoảng trắng dọc/ngắt trang thủ công để che lỗi bố cục nếu chưa kiểm tra nguyên nhân.

## Ngữ cảnh đề tài PageRank

- Giữ nhất quán quy ước ma trận của dự án: `H[target, source]`, vector PageRank là vector cột; nêu rõ quy ước trước khi trình bày công thức.
- Phân biệt ma trận liên kết `H`, ma trận Google và phép nhân dạng thưa. Giải thích cách xử lý nút treo, hệ số damping và chuẩn hóa vector đúng với phần cài đặt/thực nghiệm.
- Khi báo cáo kết quả E1–E9, lấy số liệu từ đầu ra thực tế trong `results/`; nêu cấu hình liên quan như damping, tolerance, số vòng lặp, seed và môi trường đo khi có. Không chuyển số mục tiêu trong kế hoạch thành kết quả.
- So sánh phương pháp trên cùng dữ liệu và điều kiện khi cần; phân biệt thời gian chạy, bộ nhớ, sai số và chất lượng thứ hạng. Nêu giới hạn của phép đo và tránh suy rộng vượt quá thí nghiệm.
- Dùng thuật ngữ PageRank, Power Iteration, damping factor, nút treo và spider trap nhất quán; giải nghĩa thuật ngữ tiếng Anh khi xuất hiện lần đầu nếu văn cảnh yêu cầu.

## Kiểm tra trước khi hoàn tất

- Đối chiếu thay đổi với template/quy định có sẵn và giữ thống nhất tiêu đề, ký hiệu, cách viết thuật ngữ, bảng, hình và trích dẫn.
- Kiểm tra mọi tham chiếu chéo và trích dẫn đều có đích; mọi bảng/hình đều được giới thiệu và giải thích trong văn bản.
- Nếu môi trường biên dịch có sẵn, chạy đúng trình biên dịch và chu kỳ cần thiết cho tài liệu tham khảo; xử lý lỗi LaTeX và cảnh báo tham chiếu chưa phân giải. Nếu không thể biên dịch, nói rõ điều đó và nêu các kiểm tra đã thực hiện.
- Không sửa các phần không liên quan đến yêu cầu biên tập.
