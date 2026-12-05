# Trạng thái hiện tại của ViGovBot

## Sửa lỗi review danh mục thủ tục · 2026-12-03

- **Mục tiêu:** Xử lý bốn nhận xét về chọn menu, fallback Rust, cache alias và thứ tự ứng viên.
- **Thực hiện:** Khởi tạo ứng viên trước nhánh chọn; fallback khi khởi tạo Rust lỗi; cache theo cùng snapshot nội dung alias; so khớp cụm từ theo ranh giới token ở Python/Rust và biên dịch lại WebAssembly.
- **Kết quả:** 187 kiểm thử: 186 PASS, 1 SKIPPED (localhost integration chưa bật). Kiểm thử alias sửa tại chỗ giữ nguyên kích thước/mtime xác nhận nạp alias mới và từ chối state cũ; Rust/Wasm thực chạy đạt kiểm thử thứ tự và đồng thời. Ruff và compileall đạt. Chưa kiểm chứng model/web đang chạy.


## Nạp lại web và mở rộng thông tin chung · 2026-12-03

- **Mục tiêu:** Áp dụng hành vi mới vào web đang chạy và tránh trả thông tin chung chỉ gồm định danh.
- **Thực hiện:** Khởi động lại web local tại 127.0.0.1:8000 sau khi xác nhận tiến trình cũ nạp mã trước lần sửa. GENERAL_INFORMATION truy xuất nhiều mục trong cùng thủ tục; tên mục đứng riêng giữ thủ tục đã xác minh dù PhoBERT dự đoán NEW. Chia ngân sách context cho truy vấn tổng quát và làm rõ mục tiêu hướng dẫn trong prompt, không chèn câu trả lời mẫu. Đã dừng server thử cổng 8001.
- **Kết quả:** 178 kiểm thử: 177 PASS, 1 SKIPPED; Ruff đạt. Hai lượt API thật tại cổng 8000: câu muốn đăng ký kết hôn trả giấy tờ, cách nộp và thông tin đi kèm (68,87 giây); hỏi tiếp thông tin chung giữ FOLLOW_UP và trả hồ sơ (32,80 giây). Không còn section_required ở hai lượt này. Kết quả chưa chứng minh độ đầy đủ trên mọi câu hỏi; sufficient là nhãn từ model. Khởi động web thông thường nạp được BGE-M3, trong khi phép thử offline trước đó thất bại.

## Trả lời RAG linh hoạt · 2026-12-03

- **Mục tiêu:** Hướng dẫn theo nhu cầu người dùng, không ép câu hỏi tổng quát thành bảng hoặc menu mục.
- **Thực hiện:** Bỏ hậu xử lý thay toàn bộ câu trả lời bằng bảng cách thức nộp; cho phép tổng hợp, diễn giải và chọn cách trình bày theo câu hỏi. Nhánh PhoBERT đã rõ thủ tục nhưng chưa có mục truy xuất tối đa 3 × top_k ứng viên, chọn xen kẽ theo mục trong cùng thủ tục rồi giữ top_k; không ép chọn thêm mục sau khi đã chọn thủ tục.
- **Kết quả:** 152 kiểm thử đã chạy: 151 PASS, 1 SKIPPED; Ruff, compileall và git diff --check đạt. Phép thử offline trước đó không nạp được BGE-M3; kiểm chứng web/model thật đã bổ sung tại mốc nạp lại web phía trên. Không thay dependency hay trọng số model.

## Chỉ mục Rust cho RAG · 2026-12-02

- **Mục tiêu:** Giảm độ trễ đối chiếu danh mục và dựng menu.
- **Thực hiện:** Runtime laptop đã dùng module Rust qua Wasmtime, tái sử dụng danh mục và chỉ mục SQLite.
- **Kết quả:** Menu hộ tịch mất 1,950 giây ở lượt đầu và 0,099 / 0,084 giây ở hai lượt kế tiếp.

## Cây quyết định trong chat · 2026-12-02

- **Mục tiêu:** Cho phép quan sát routing ngay trong giao diện local.
- **Thực hiện:** Web nhận sự kiện phân loại, đối chiếu thủ tục và các bước RAG theo nhánh đã chạy.
- **Kết quả:** Ca hỏi hộ tịch hiển thị 8 ứng viên và quyết định yêu cầu chọn thủ tục.

> Cập nhật: 2026-11-09. Mốc nghiên cứu/demo hiện tại đã được đóng.
> Báo cáo tổng kết và ranh giới bằng chứng nằm tại
> [báo cáo kết thúc nghiên cứu/demo](../reports/bao-cao-ket-thuc-nghien-cuu-demo.md).

## Trạng thái mốc

ViGovBot đã hoàn thành mục tiêu xây dựng prototype nghiên cứu cho hỏi đáp
thủ tục hành chính tiếng Việt. Repository giữ mã nguồn, cấu hình, kiểm
thử, Dataset v3, artifact đánh giá và tài liệu cần thiết để kiểm tra lại
kết quả. Mốc này không đại diện cho một hệ thống production.

Trên máy đóng mốc, các container, image, volume và network Docker của
ViGovBot đã được gỡ. `compose.yaml` và các hướng dẫn vẫn được giữ là
công thức tái lập; chúng không chứng minh runtime hiện đang hoạt động.

## Kết quả đã chốt

- Pipeline canonical bao phủ ingestion PDF/OCR, chunking theo cấu trúc, embedding
  BGE-M3, chỉ mục FAISS/SQLite, routing, hội thoại nhiều lượt, generation có
  ràng buộc bằng chứng, QLoRA và evaluation.
- PhoBERT bốn head cùng lớp adapter/catalog/state triển khai phân loại phạm vi,
  flow, mã thủ tục và section intent. Benchmark router v2 trên 1.246 mẫu ghi
  nhận Scope Accuracy 96,95%, Action Accuracy 91,33% và Strict E2E Accuracy 74,08%.
- Benchmark PA1 lưu kết quả cho sáu cấu hình Base, RAG, QLoRA v1, QLoRA v1 +
  RAG, QLoRA v2 và QLoRA v2 + RAG. QLoRA v2 + RAG dẫn đầu EM, key facts và
  citation recall trong snapshot, nhưng không dẫn đầu mọi metric Judge.
- Signed state v3 giữ câu hỏi, menu, mã thủ tục và section intent qua nhiều
  lượt; retrieval loại context khác mã trước generation.
- CLI `vigov`, web UI/API cục bộ, Docker profiles, cấu hình training/evaluation
  và các hướng dẫn phục hồi được giữ trong repository.

## Phần chưa hoàn thành

- Chưa chạy lại toàn bộ benchmark model sau các thay đổi state và section intent.
- QLoRA v2 + RAG còn invalid citation 30,35% trong snapshot PA1; abstention và
  unsupported answer chưa đạt mức phù hợp cho triển khai thực tế.
- Lần prediction QLoRA v2 + RAG hoàn thành 637/638 case do một lỗi HTTP 502.
- Chưa có bằng chứng về tải lớn, high availability, xác thực người dùng,
  TLS, session store phân tán hoặc giám sát production.

## Ngoài phạm vi mốc

- Chứng nhận hệ thống production hoặc cam kết SLA.
- Khẳng định thông tin thủ tục luôn còn hiệu lực mà không cập nhật nguồn.
- Tối ưu cho máy cấu hình yếu hoặc vận hành không có GPU.
- Reranker cross-encoder online; runtime hiện dùng direct FAISS top-k.

## Điểm bắt đầu nếu phát triển lại

1. Checkout tag `vigovbot-research-v1` để phục hồi mốc này.
2. Tạo branch mới từ tag hoặc `main`; không viết lại lịch sử mốc.
3. Phục hồi dependency, corpus và model theo
   [tài liệu setup](../setup/development.md),
   [hướng dẫn Docker](../setup/docker.md),
   [phục hồi PhoBERT](../guides/phobert-model-recovery.md) và
   [phục hồi QLoRA](../guides/qlora-model-restore.md).
4. Chạy preflight và test phù hợp trước khi chạy model hoặc benchmark thật.
5. Dùng các mục chưa hoàn thành trong [roadmap](roadmap.md) làm backlog.

## Giữ câu hỏi và định danh thủ tục trong RAG v2 · 2026-12-05

- **Mục tiêu:** Tránh gán sai thủ tục khi hỏi một mục hoặc khi mã đứng cuối câu.
- **Thực hiện:** Giữ câu hỏi gốc khi cập nhật mục, nhận mã trước dấu chấm kết câu và dùng kết quả semantic trực tiếp khi catalog chưa xác định được thủ tục.
- **Kết quả:** 135 kiểm thử đạt, một ca bỏ qua trong năm nhóm routing và retrieval. Các ca hồi quy kiểm tra cả chi tiết bước trong prompt và việc giữ nhánh semantic khi tên chỉ trùng một phần.
