# Thay đổi hệ thống

## Sửa lỗi review danh mục thủ tục · 2026-12-03

- **Mục tiêu:** Xử lý bốn nhận xét về chọn menu, fallback Rust, cache alias và thứ tự ứng viên.
- **Thực hiện:** Khởi tạo ứng viên trước nhánh chọn; fallback khi khởi tạo Rust lỗi; cache theo nội dung alias; so khớp cụm từ theo ranh giới token ở Python/Rust.
- **Kết quả:** 187 kiểm thử: 186 PASS, 1 SKIPPED (localhost integration chưa bật). WebAssembly đã biên dịch lại và chạy kiểm thử thứ tự/đồng thời; alias mới vô hiệu hóa state cũ. Ruff và compileall đạt; chưa kiểm chứng model/web đang chạy.

## Câu trả lời dài và JSON bị cắt · 2026-12-03

- **Mục tiêu:** Khắc phục lỗi căn cứ pháp lý và cải thiện câu trả lời quy trình nhiều lượt.
- **Thực hiện:** Log ghi nhận hai lần sinh chạm giới hạn trước validation; điều chỉnh ngân sách laptop, xử lý tiền tố câu trả lời bị cắt và hướng dẫn phân biệt nhánh quy trình.
- **Kết quả:** Đang kiểm thử hồi quy và model thật.

## Nạp lại web và mở rộng thông tin chung · 2026-12-03

- **Mục tiêu:** Áp dụng hành vi mới vào web đang chạy và tránh trả thông tin chung chỉ gồm định danh.
- **Thực hiện:** Khởi động lại web local tại 127.0.0.1:8000 sau khi xác nhận tiến trình cũ nạp mã trước lần sửa. GENERAL_INFORMATION truy xuất nhiều mục trong cùng thủ tục; tên mục đứng riêng giữ thủ tục đã xác minh dù PhoBERT dự đoán NEW. Chia ngân sách context cho truy vấn tổng quát và làm rõ mục tiêu hướng dẫn trong prompt, không chèn câu trả lời mẫu. Đã dừng server thử cổng 8001.
- **Kết quả:** 178 kiểm thử: 177 PASS, 1 SKIPPED; Ruff đạt. Hai lượt API thật tại cổng 8000: câu muốn đăng ký kết hôn trả giấy tờ, cách nộp và thông tin đi kèm (68,87 giây); hỏi tiếp thông tin chung giữ FOLLOW_UP và trả hồ sơ (32,80 giây). Không còn section_required ở hai lượt này. Kết quả chưa chứng minh độ đầy đủ trên mọi câu hỏi; sufficient là nhãn từ model. Khởi động web thông thường nạp được BGE-M3, trong khi phép thử offline trước đó thất bại.

## Trả lời RAG linh hoạt · 2026-12-03

- **Mục tiêu:** Hướng dẫn theo nhu cầu người dùng, không ép câu hỏi tổng quát thành bảng hoặc menu mục.
- **Thực hiện:** Bỏ hậu xử lý thay toàn bộ câu trả lời bằng bảng cách thức nộp; cho phép tổng hợp, diễn giải và chọn cách trình bày theo câu hỏi. Nhánh PhoBERT đã rõ thủ tục nhưng chưa có mục truy xuất tối đa 3 × top_k ứng viên, chọn xen kẽ theo mục trong cùng thủ tục rồi giữ top_k; không ép chọn thêm mục sau khi đã chọn thủ tục.
- **Kết quả:** 152 kiểm thử đã chạy: 151 PASS, 1 SKIPPED; Ruff, compileall và git diff --check đạt. Chạy thật với cấu hình laptop bị chặn trước generation bởi lỗi BGE-M3 không nạp được processor/tokenizer, ở cả .venv và Python hệ thống; chưa xác nhận chất lượng đầu ra Qwen thực tế. Không thay dependency hay trọng số model.

## Chỉ mục Rust cho RAG · 2026-12-02

- **Mục tiêu:** Tăng tốc luồng RAG trên máy cá nhân bằng Rust ở bước có chi phí đo được.
- **Thực hiện:** Đối chiếu xếp hạng Python và Rust, đo API trước và sau thay đổi.
- **Kết quả:** Đã cài backend Rust và chạy lại hai ca hỏi thật trên máy.

## Cây quyết định trong chat · 2026-12-02

- **Mục tiêu:** Hiển thị căn cứ quyết định khi người dùng gửi câu hỏi.
- **Thực hiện:** Thêm cây xử lý theo từng model trên giao diện chat.
- **Kết quả:** Đã kiểm chứng lượt hỏi về giấy tờ hộ tịch trên máy cá nhân.

## Preflight bắt buộc trước khi chạy web - 2026-11-09

- **Mục tiêu:** Phát hiện dependency và artifact bắt buộc bị thiếu trước khi mở web, nhưng không bắt buộc mọi model tùy chọn phải sẵn sàng.
- **Thực hiện:** Thêm `vigov web-check`; tích hợp kiểm tra nhanh vào `vigov web`, phân loại vector/PhoBERT/cache/device/port là bắt buộc và Ollama/QLoRA/backend riêng là cảnh báo.
- **Kết quả:** Preflight profile CPU đạt với một cảnh báo service tùy chọn; profile CUDA native dừng đúng khi CUDA không khả dụng. Bốn unit test đạt; Docker không còn chờ model-init và QLoRA import chuyển sang profile tùy chọn.

## Bundle recovery tự chứa cho PhoBERT và QLoRA v2 - 2026-11-09

- **Mục tiêu:** Chỉ cần chuyển thư mục `recovery/` sang máy mới và chạy script của từng model để tạo runtime.
- **Thực hiện:** Gom script, manifest và checkpoint/adapter vào `recovery/phobert/` và `recovery/qlora_v2/`; đổi CLI sang các bundle mới, giữ trọng số lớn ngoài Git thường.
- **Kết quả:** `python recovery/phobert/restore.py` đã tái tạo runtime 542.106.330 byte; cả sáu file trùng SHA-256 với runtime trước kiểm thử. QLoRA v2 mới chỉ kiểm tra cấu trúc/dry-run, chưa merge theo phạm vi yêu cầu.

## Gom logic phục hồi model vào scripts - 2026-11-09

- **Mục tiêu:** Đặt toàn bộ công cụ phục hồi PhoBERT và QLoRA v2 tại vị trí script dễ tìm.
- **Thực hiện:** Chuyển logic khỏi `src/vigovbot/training/` sang `scripts/recovery/`; đổi CLI và kiểm thử gọi trực tiếp script tương ứng.
- **Kết quả:** Hai script độc lập và hai lệnh CLI dry-run đều xác minh bundle thành công; ba unit test PhoBERT đạt.

## Phân cấp và kiểm thử phục hồi PhoBERT v3 - 2026-11-09

- **Mục tiêu:** Tách rõ bundle phục hồi, checkpoint runtime và hồ sơ training PhoBERT; cho phép máy mới tái tạo runtime có kiểm tra toàn vẹn.
- **Thực hiện:** Chuyển checkpoint gốc vào `recovery/checkpoint`, hồ sơ tái lập vào `training/`; bổ sung manifest SHA-256, CLI `vigov train restore-phobert`, runtime path mới và hướng dẫn chuyển máy.
- **Kết quả:** Phục hồi thật 542.106.330 byte sang `runtime/checkpoint` đạt, sáu checksum nguồn/đích trùng khớp và ba unit test đạt. Chưa lặp lại suy luận vì Docker Desktop đang tắt và Python host hiện không có PyTorch/Transformers.

## Phân nhóm artifact QLoRA v2 theo trách nhiệm - 2026-11-09

- **Mục tiêu:** Không để ảnh báo cáo, GGUF và Modelfile nằm lẫn ở gốc thư mục model.
- **Thực hiện:** Chuyển ảnh sang `result/training-qlora_v2/plots/`; gom GGUF Q8_0 và Modelfile chạy vào `model/qlora_v2/runtime/`; tách đầu ra phục hồi trung gian sang `build/` và giữ bundle tại `recovery_adapter/`.
- **Kết quả:** Cấp gốc QLoRA v2 chỉ còn các nhóm `recovery_adapter`, `runtime`, `training_run` và README. QLoRA v1 không thay đổi theo yêu cầu; không chạy test hoặc merge model.

## Triển khai luồng phục hồi QLoRA v2 từ adapter - 2026-11-09

- **Mục tiêu:** Cho phép máy mới tái tạo model QLoRA v2 hoàn chỉnh từ bundle PEFT rút gọn thay vì chuyển GGUF 8,1 GB.
- **Thực hiện:** Tạo bundle 177.420.652 byte có checksum; thêm manifest, CLI `vigov train restore` và luồng tải base, merge BF16, đổi GGUF Q8_0, import Ollama; tài liệu hóa lưu trọng số ngoài Git thường.
- **Kết quả:** Hoàn thiện source và hướng dẫn; theo yêu cầu chưa chạy test, download model nền, merge, chuyển GGUF hoặc import Ollama trên máy hiện tại. Revision base lịch sử vẫn là `main`, công cụ chặn mặc định đến khi ghim commit SHA hoặc cho phép tường minh.

## Tách model runtime khỏi outputs - 2026-11-09

- **Mục tiêu:** Dùng `model/` làm nơi duy nhất chứa QLoRA v2 và PhoBERT runtime, không trộn trọng số lớn với artifact sinh trong `outputs/`.
- **Thực hiện:** Di chuyển hai thư mục model, ignore toàn bộ `model/` và cập nhật cấu hình, Docker, script cùng tài liệu sử dụng đường dẫn mới.
- **Kết quả:** QLoRA v2 và PhoBERT đã nằm trong `model/`; SHA256 PhoBERT và kích thước GGUF đạt, Compose hợp lệ, PhoBERT nạp checkpoint mới và phân loại live thành công. Sáu test đường dẫn/config/tài liệu đạt; một test rộng ngoài phạm vi vẫn kỳ vọng `top_k: 15` thay vì cấu hình hiện có `5`.

## Chuẩn hóa đường dẫn tương đối trong artifact đánh giá - 2026-11-09

- **Mục tiêu:** Loại đường dẫn tuyệt đối theo máy chạy khỏi kết quả training và evaluation để artifact có thể chuyển giữa các checkout.
- **Thực hiện:** Chuẩn hóa kết quả hiện có dưới `result/`; bổ sung serialization theo gốc repository và khả năng đọc tương thích manifest tuyệt đối cũ.
- **Kết quả:** Không còn tham chiếu `C:\Users` trong `result/`; 38 JSON và 4 JSONL thay đổi parse hợp lệ, 28 test evaluation, Ruff, compileall và kiểm tra tài liệu đạt.

## Khóa truy xuất theo thủ tục qua chuỗi menu hai bước - 2026-11-08

- **Mục tiêu:** Ngăn lượt chọn mục sau khi đã chọn thủ tục rồi truy xuất semantic sang mã thủ tục khác.
- **Thực hiện:** Giữ `code` trong snapshot pending của menu section, phục hồi mã từ `selected` cho state v3 cũ và lọc chặn context khác mã trước generation; bổ sung hồi quy đúng chuỗi chọn `1.000055` rồi `SUBMISSION_METHOD`.
- **Kết quả:** 179 test liên quan đạt. API live ba lượt trả `procedure_direct`, chỉ nguồn `1.000055` và section `submission_deadline_fee`; Web Docker healthy.

## Hợp nhất chuẩn hóa tiếng Việt bỏ dấu - 2026-11-06

- **Mục tiêu:** Loại các primitive Unicode bỏ dấu trùng lặp gây sai khác matching giữa retrieval, routing, prompt và chunking.
- **Thực hiện:** Đưa NFD/casefold/bỏ dấu vào `fold_vietnamese`; routing, retrieval, prompt, chunking và taxonomy dùng chung primitive, còn sửa “đăng kí”, co khoảng trắng và token ASCII là policy có tên riêng.
- **Kết quả:** Hoàn tất source trên nhánh `codex/section-intent-state-retrieval`; 171 test liên quan, Ruff, compileall và diff check đạt. Chưa triển khai runtime thật.

## Khóa section intent qua bước chọn thủ tục - 2026-11-06

- **Mục tiêu:** Không để mất mục dữ liệu người dùng hỏi khi hội thoại phải mở menu chọn mã thủ tục trước retrieval.
- **Thực hiện:** Nâng signed state lên v3; lưu pending request bất biến; phục hồi atomic khi chọn thủ tục; thêm trace, invariant, filter mã/section và constraint `step_number` tách khỏi taxonomy.
- **Kết quả:** Hoàn tất source trên nhánh `codex/section-intent-state-retrieval`; 133 test conversation/routing/server, Ruff, compileall, test tài liệu và diff check đạt. Chưa chạy lại 97 case bằng model thật hoặc triển khai runtime.

## Tổng hợp đầy đủ các chunk nối tiếp trong cùng mục RAG - 2026-11-04

- **Mục tiêu:** Không để QLoRA + RAG chỉ trả lời từ chunk đầu khi nhiều chunk của cùng thủ tục và cùng mục đã được đưa vào prompt.
- **Thực hiện:** Gắn thứ tự các mảnh cùng thủ tục/mục vào prompt; hậu kiểm phần nội dung mới của từng mảnh, sinh lại khi model bỏ sót và dùng fallback chỉ nối đoạn evidence gốc chưa xuất hiện nếu lần sửa vẫn thiếu.
- **Kết quả:** 80 test RAG/server liên quan, compileall và diff check đạt. Web Docker healthy; live `qwen-rag-qlora` với mã 6.006714 dùng đủ hai chunk, trả cả hạn 28/3, 15/4, nhánh phân cấp và xử lý báo cáo sai quy định với `answer/sufficient`.

## Khóa các lỗi hồi quy QLoRA + RAG cần chạy lại - 2026-11-04

- **Mục tiêu:** Sửa các nhánh runtime gây mất ý định mục sau khi chọn thủ tục, phát hành câu trả lời bị cắt và báo đủ bằng chứng khi thực tế không có thông tin.
- **Thực hiện:** Giữ ý định `bước N` qua menu chọn thủ tục, giới hạn citation theo evidence duy nhất, buộc câu trả lời thiếu thông tin dùng `abstain` và không trả output khi lần sinh/sửa vẫn hết token hoặc thiếu ngân sách context.
- **Kết quả:** 115 test routing/conversation/follow-up liên quan, Ruff và compileall đạt; đã lưu manifest 107 case hồi quy để chạy lại. Chưa chạy inference lại trên model QLoRA + RAG nên kết quả model thật còn `PENDING_VERIFICATION`.

## Giới hạn legacy retrieval cho kết quả và bảo toàn các hàng cách nộp - 2026-11-04

- **Mục tiêu:** Không truy xuất toàn bộ thủ tục khi người dùng chọn `RESULT` trên corpus legacy, đồng thời không để model chỉ lặp lại tiêu đề "Hình thức nộp".
- **Thực hiện:** Bổ sung bộ lọc theo tiêu đề kết quả legacy và chỉ dẫn sinh câu trả lời phải giữ đủ từng hàng hình thức nộp; cập nhật hồi quy cho follow-up, conversation v2, PhoBERT và prompt.
- **Kết quả:** Hoàn tất. 89 test liên quan, compileall và `git diff --check` đạt; kiểm tra live QLoRA v2 + RAG trả đủ ba cách nộp và chỉ một context kết quả cho mã 1.000894.

## Loại bỏ giới hạn cắt cứng câu trả lời RAG - 2026-11-03

- **Mục tiêu:** Ngăn nhánh sửa JSON ép câu trả lời dừng đúng 600/800 ký tự và bảo toàn các nội dung quan trọng liên quan trực tiếp đến câu hỏi.
- **Thực hiện:** Bỏ `maxLength` khỏi schema sửa lỗi; viết lại cô đọng từ cùng evidence, tăng ngân sách sửa tối đa 1.024 token khi context cho phép và từ chối kết quả nếu vẫn hết token.
- **Kết quả:** Hoàn tất. 70 kiểm thử routing/server/UI/config đạt; Web live trả câu trả lời 1.032 ký tự, `finish_reason: stop`, kết thúc đủ câu và không lộ JSON. Nhánh sửa không còn `maxLength` và không phát hành output khi hết token hoặc thiếu context để sửa an toàn.

## Tóm tắt lại câu trả lời RAG khi vượt giới hạn sinh - 2026-11-02

- **Mục tiêu:** Không để JSON hoặc câu trả lời dang dở xuất hiện trên Web khi model RAG dùng hết ngân sách token.
- **Thực hiện:** Phát hiện `done_reason: length` và sinh lại từ cùng bằng chứng với hợp đồng tóm tắt tối đa 800 ký tự; nếu lần hai vẫn hết token thì trả lỗi có kiểm soát.
- **Kết quả:** Hoàn tất. Hai ca hồi quy xác nhận lần tóm tắt thành công được trả dưới dạng câu trả lời sạch và lần tóm tắt tiếp tục hết token bị chặn; kiểm tra live câu hỏi đăng ký kết hôn trả 992 ký tự hoàn chỉnh, không lộ JSON.

## Tích hợp QLoRA merge và QLoRA + RAG vào Web - 2026-11-02

- **Mục tiêu:** Bổ sung hai lựa chọn QLoRA không RAG và QLoRA + RAG trên Web, dùng chung model merge `qwen-qlora:latest` đã xuất GGUF, đồng thời giữ nguyên Base/RAG và lịch sử riêng từng model.
- **Thực hiện:** Cập nhật cấu hình Web host/Docker, hợp đồng mode QLoRA trên Ollama và bước khởi tạo model merge trong Compose; bổ sung kiểm thử API/config liên quan.
- **Kết quả:** Hoàn tất. Ollama đã nhận `qwen-qlora:latest` từ GGUF 8,09 GB; Web healthy tại `http://127.0.0.1:8001`, `/api/models` trả đủ bốn lựa chọn. API live xác nhận `qwen-qlora` trả `mode: qlora`, không nguồn và `qwen-rag-qlora` đi qua `mode: rag` với luồng làm rõ thủ tục.

## Lọc PA1-clean và chấm lại bốn mô hình từ prediction hiện có - 2026-11-02

- **Mục tiêu:** Loại bốn case có nguy cơ chồng lấn nội dung SFT khỏi benchmark PA1 và tái tính kết quả Base, RAG, QLoRA, QLoRA+RAG mà không train hoặc chạy inference lại.
- **Thực hiện:** Tạo cohort dẫn xuất 634 case, giữ nguyên ID và prediction lịch sử; tổng hợp lại từng metric theo đúng denominator khả dụng từ `case-scores.jsonl`.
- **Kết quả:** Hoàn tất cohort `test_rag_pa1_clean.jsonl` gồm 634 case và gói `outputs/evaluation/pa1-clean-634`; cả bốn run đủ 634 ID, không chạy inference. Các thay đổi metric nhỏ, thứ hạng kết luận không đổi.

## Ngăn kế thừa nhãn mục khi đổi thủ tục hành chính mới - 2026-11-01

- **Mục tiêu:** Khắc phục lỗi khi chuyển sang thủ tục mới hoặc cụm từ tìm kiếm chủ đề mới (như *"Kiểm định viên"*), hệ thống vẫn kế thừa thủ tục cũ (như *"Đăng ký kết hôn"*) và nhãn mục cũ (như `DOSSIER`, `LEGAL_BASIS`) từ lượt trước; đồng thời sửa lỗi khi người dùng chọn thủ tục từ menu danh sách (bằng số thứ tự như "1") nhưng hệ thống tự ý nhảy vào sinh câu trả lời (thường là Trình tự thực hiện) thay vì xuất menu các mục nội dung (sections) cho người dùng lựa chọn tiếp.
- **Thực hiện:**
  - `src/vigovbot/rag/phobert_router.py`: Nhận diện đổi thủ tục (`switched_procedure`) dựa trên cả định danh trực tiếp và kết quả phát hiện thủ tục từ cụm từ khóa (`clarifier.discover`); không truyền văn bản câu trả lời của thủ tục cũ làm ngữ cảnh; cưỡng chế luồng `NEW` và xóa nhãn mục khi câu hỏi là định danh thủ tục trần hoặc không có mục tường minh.
  - `src/vigovbot/rag/conversation.py`: Đặt lại luồng hội thoại thành `NEW`, xóa `sections` kế thừa khi đổi thủ tục; kích hoạt catalog discovery cho cả backend PhoBERT khi gặp cụm từ tìm kiếm trong danh mục để mở menu chọn thủ tục (`menu_result("procedure", ...)`); sửa điều kiện kiểm tra lựa chọn thủ tục (`procedure_selection = bool(option and menu and (menu.get("kind") == "procedure" or menu.get("confirmation")))`) tại vòng lặp kiểm tra mục nội dung để luôn xuất menu sections khi người dùng vừa chọn thủ tục từ menu mà câu hỏi ban đầu chưa có mục cụ thể.
  - `src/vigovbot/rag/clarification.py`: Mở rộng `is_bare_identity` hỗ trợ lược bỏ các cụm từ hội thoại tự nhiên quanh tên thủ tục ("còn...", "thế còn...", "cho tôi hỏi về...", "...thì sao").
  - Tái khởi động dịch vụ web trong Docker (`docker compose restart web`) và kiểm thử trực tiếp trên endpoint live `http://127.0.0.1:8001/api/chat`.
  - Thêm kiểm thử hồi quy trong `tests/test_phobert_router.py` và `tests/test_four_head_routing.py`.
- **Kết quả:** Khi hỏi sang thủ tục khác bằng tên/mã hoặc từ khóa tìm kiếm (như *"Kiểm định viên"*), chatbot chuyển đúng sang `NEW` và xuất menu thủ tục; khi người dùng chọn 1 thủ tục trong menu, chatbot hiển thị tiếp menu 13 mục nội dung của thủ tục đó thay vì tự ý chọn mục để trả lời. Toàn bộ 124 bài kiểm thử định tuyến và kiểm thử trực tiếp 3 bước trên live API đều đạt 100%.

## Chuẩn hóa Unicode và câu trả lời hoàn chỉnh bộ dữ liệu dataset_v3/fintuning - 2026-11-01

- **Mục tiêu:** Loại bỏ triệt để hiện tượng phân mảnh token do dấu thanh tách rời và mở rộng các câu trả lời siêu ngắn thành câu hoàn chỉnh phục vụ huấn luyện mô hình SFT Qwen2.5-7B-Instruct.
- **Thực hiện:** Lưu dự phòng `train.jsonl.bak` và `val.jsonl.bak`; chuẩn hóa toàn bộ văn bản về Unicode NFC; hàn gắn 12 ca lỗi dấu thanh tách rời và dấu thanh trôi nổi trong PDF context; mở rộng 24 câu trả lời cộc lốc (< 10 ký tự) thành câu trả lời ngữ cảnh đầy đủ, đồng bộ đồng thời `reference_answers`, `key_facts_required` và `fact_evidence`.
- **Kết quả:** Cả hai file tại `Data/dataset_v3/fintuning/` (Train 1.931 dòng, Val 827 dòng) đều đạt 100% Draft 2020-12 schema, 0 lỗi chuyển đổi SFT conversation, 0 lỗi dấu thanh tách rời, 0 câu trả lời cộc lốc, và bảo toàn Zero Leakage giữa Train và Val. 19 test evaluation/SFT unittest đều đạt.

## Xây dựng 2 bộ benchmark đánh giá RAG theo tỉ lệ - 2026-11-01

- **Mục tiêu:** Tạo hai bộ dữ liệu kiểm thử RAG chuẩn hóa từ ba file nguồn trong `Data/dataset_v3/test_rag`, ưu tiên hệ thống tỉ lệ tự nhiên (phân bố lĩnh vực, nhãn section, dạng hội thoại, độ phủ thủ tục) và bảo đảm chất lượng hơn số lượng.
- **Thực hiện:** Khử trùng lặp ID `GOLDEN_V3_005568` trong `follow_v2` (giữ 158 mẫu mỏ neo); thêm `scripts/build_test_rag_benchmark.py` xuất 2 tập benchmark độc lập: Phương án 1 (638 mẫu cân bằng 6 tỉ lệ vàng, Đất đai ~23%, Section đều 16-24%, Single/Multi 50/50, 406 thủ tục) và Phương án 2 (917 mẫu bao phủ 100% toàn bộ 808 thủ tục với 1 câu hỏi tốt nhất/thủ tục, 66 ca bẫy unanswerable, Đất đai ~24,3%).
- **Kết quả:** Hoàn tất xuất `test_rag_pa1_ratio_balanced.jsonl` (638 dòng, 4,1 MB) và `test_rag_pa2_max_procedure_coverage.jsonl` (917 dòng, 5,4 MB). Toàn bộ 1.555 bản ghi đạt 100% `golden_dataset.schema.json`, 0 ID trùng lặp, 0 leakage với tập train/val fine-tuning và test router. Script kiểm tra Ruff sạch.

## Gom case Golden theo tên thủ tục trùng - 2026-10-30

- **Mục tiêu:** Tập hợp các case Golden đề cập tên thủ tục trùng vào đúng thư mục nhóm để kiểm duyệt các trường hợp cùng tên nhưng khác mã.
- **Thực hiện:** Thêm collector khớp tên chuẩn hóa trên câu hỏi, truy vấn độc lập và lịch sử hội thoại, chọn nhóm có tên dài nhất và ghi case nguyên dòng kèm summary định danh ground truth vào từng folder.
- **Kết quả:** Hoàn tất cho 46 nhóm với 794 case; 539 case khớp mã trong nhóm, 255 case dùng mã ngoài nhóm và 3 case thiếu định danh nguồn. Golden, split và metadata nguồn không bị sửa.

## Sửa Golden smoke trùng tên thủ tục - 2026-10-30

- **Mục tiêu:** Loại bỏ sai lệch routing do Golden yêu cầu một mã thủ tục cụ thể nhưng câu hỏi chỉ nêu tên trùng với nhiều bản ghi trong catalog.
- **Thực hiện:** Bổ sung mã `1.115490` cho `GOLDEN_V3_006630`, đồng bộ Golden/SFT, thêm kiểm tra ứng viên định danh mơ hồ và hồi quy giữ hành vi hỏi làm rõ khi thiếu mã.
- **Kết quả:** Golden/SFT local đã đồng bộ; 52 test tập trung và full suite 402 test đều đạt (15 skipped); validator 7.100 case, Ruff, compile và diff check đều đạt. Smoke lần 3 chạy mới 10/10 case thành công, route accuracy 100%; `GOLDEN_V3_006630` truy xuất đúng mã `1.115490` và trả `answer`. Hai lỗi action độc lập còn lại là `GOLDEN_V3_001984` và `GOLDEN_V3_005750`.

## Hiển thị trạng thái đánh giá cho từng câu trả lời Web - 2026-10-30

- **Mục tiêu:** Cho người dùng biết câu trả lời là đầy đủ, một phần, cần làm rõ hay từ chối; đồng thời thấy mức bằng chứng và cách truy xuất.
- **Thực hiện:** Bổ sung `evidence_status` vào payload công khai và bảng trạng thái tiếng Việt trên cả luồng streaming lẫn non-streaming; hiển thị action, evidence, retrieval, lý do quyết định, phạm vi, loại lượt và section.
- **Kết quả:** 114 test liên quan, Ruff, compile và `git diff --check` đạt. Web Docker healthy; `/api/chat` và `/api/chat/stream` thật cùng trả `action=abstain`, `evidence_status=missing`, `retrieval_strategy=procedure_direct`. Chưa kiểm tra trực quan vì phiên Computer Use không có trình duyệt khả dụng.

## Từ chối theo bằng chứng truy xuất và bảo toàn Unicode - 2026-10-30

- **Mục tiêu:** Chỉ từ chối dữ liệu hồ sơ khi context thực sự không hỗ trợ định danh được hỏi; không gán cứng kết quả theo tiền tố mã và không làm hỏng tiếng Việt.
- **Thực hiện:** Truy xuất tài liệu trước, so khớp định danh riêng trong câu hỏi với context rồi mới quyết định `missing/abstain`; nếu context chứa định danh thì tiếp tục generation. Chuỗi phản hồi được lưu UTF-8 đúng.
- **Kết quả:** 112 test tập trung, Ruff, compile và `git diff --check` đạt. Đối chiếu Golden nhận đúng 150/150 ca không trả lời, 0/6.950 ca còn lại bị đánh dấu nhầm. Web Docker healthy; API thật trả `identifier_not_in_evidence`, có retrieval và tiếng Việt không chứa ký tự thay thế.

## Bổ sung 150 ca không có câu trả lời cho golden v3 - 2026-10-30

- **Mục tiêu:** Bổ sung 150 câu hỏi thực tế không thể trả lời từ tài liệu thủ tục, có danh tính thủ tục được lấy từ PDF và metadata nguồn.
- **Thực hiện:** Đối chiếu 138 cặp PDF/metadata trong `Data/dataset_v3/linh_vuc_thieu`; thêm 150 ca `is_unanswerable=true`, `expected_action=abstain` thuộc năm tình huống vận hành hồ sơ và 30 mẫu diễn đạt.
- **Kết quả:** Hoàn tất; `golden_all.jsonl` có 7.100 bản ghi, 150 ca mới đều hợp lệ schema, có cặp nguồn, không trùng ID/bản ghi và không có ứng viên gần-trùng ở ngưỡng SequenceMatcher 0,90.

## Chuẩn hóa golden_all v3 theo schema — 2026-10-30

- **Mục tiêu:** Gộp hai bộ golden lĩnh vực thành một file cuối và chuẩn hóa toàn bộ bản ghi theo `schema/golden_dataset.schema.json`.
- **Thực hiện:** Thống nhất ID `GOLDEN_V3_*`; tách `validation_audit` sang sidecar; map các giá trị cũ; bổ sung 19 domain vào enum; giữ nguyên hai thư mục nguồn.
- **Kết quả:** 6.950/6.950 bản ghi hợp lệ `golden_dataset.schema.json`, 0 ID trùng; audit tách riêng 3.797 bản ghi; giữ backup trước chuẩn hóa và báo cáo mapping. 14 unit test schema/SFT đạt.

## Giữ lại semantic hits khi chưa nhận diện mã thủ tục - 2026-10-29

- **Mục tiêu:** Không bỏ các chunk semantic đã tìm được chỉ vì catalog không nhận diện được tên thủ tục.
- **Thực hiện:** Giữ hits theo từng yêu cầu chưa có mã; dùng lại chúng làm evidence và ghi strategy `semantic`. Mã tường minh ngoài catalog không vào fallback.
- **Kết quả:** AST và `git diff --check` đạt; chưa chạy unit test hoặc API.

## Rewrite MIXED_SCOPE khi không có vế được xác nhận - 2026-10-29

- **Mục tiêu:** Cho phép rewrite chọn lọc khi câu MIXED_SCOPE tách thành nhiều vế nhưng PhoBERT chưa xác nhận được vế nào.
- **Thực hiện:** Cho phép rewrite nếu PhoBERT không xác nhận vế hành chính độc lập nào và tổng số vế không quá 8; vẫn chặn khi có nhiều vế hành chính được xác nhận.
- **Kết quả:** AST và `git diff --check` đạt; chưa chạy unit test hoặc API.

## Câu hỏi có số thứ tự khi không có menu - 2026-10-29

- **Mục tiêu:** Để câu hỏi mới như “thủ tục 1” đi qua router khi không có menu lựa chọn hợp lệ.
- **Thực hiện:** `direct_choice` chỉ coi selection có cấu trúc là lựa chọn khi menu vắng mặt; văn bản có số được chuyển tới router. Trạng thái được truyền nhưng không xác thực vẫn giữ lỗi lựa chọn hết hạn.
- **Kết quả:** AST và `git diff --check` đạt; chưa chạy unit test hoặc API.

## Tích hợp BAAI/bge-reranker-v2-m3 - 2026-10-29

- **Mục tiêu:** Lấy top 10 ứng viên retrieval, rerank và đưa top 3 vào model trả lời.
- **Thực hiện:** Tích hợp cross-encoder vào cả pipeline RAG cũ và luồng PhoBERT; truy hồi 10 ứng viên, rerank rồi gửi tối đa 3 đoạn; thêm trace, fallback và cache model Docker.
- **Kết quả:** Model revision đã ghim được tải vào volume Hugging Face; smoke model 10→3, API RAG, web health, 40 test tập trung và tài liệu đạt. Sau benchmark độ trễ, runtime tích hợp và cache model đã được gỡ theo yêu cầu tiếp theo; báo cáo benchmark được giữ tại `docs/reports/reranker-latency-20261029.md`. Một bộ test rộng hơn có 1 lỗi mismatch adapter tồn tại ngoài phạm vi; chưa benchmark chất lượng retrieval.


## Định danh bốn cấu hình và phạm vi metric v3.2 — 2026-10-28

- **Mục tiêu:** Chấm chung Base, fine-tuning, RAG và fine-tuning + RAG đúng khả năng.
- **Thực hiện:** architecture bắt buộc; Base/fine-tuning không có retrieval/context;
  điểm không áp dụng phải bỏ qua hoặc not_applicable. Fine-tuning có revision
  adapter/checkpoint. Bỏ actual_route và điểm phân loại ngoài phạm vi.
- **Kết quả:** 44 kiểm thử schema/tài liệu đạt. Ví dụ chuyển sang v3.2.
  Chỉ sửa schema, ví dụ, test và tài liệu; không sửa runtime hoặc JSONL cũ.

## Bổ sung dữ liệu chấm RAG/retrieval v3.1 — 2026-10-28

- **Mục tiêu:** Thiết kế prediction và golden theo đầu vào cần cho từng nhóm metric.
- **Thực hiện:** Bắt buộc trace query/sub-query, nội dung context/prompt, action,
  citation và latency khi success; measurement provider có trạng thái/lý do.
  Golden thêm evaluation_plan và liên kết bằng chứng/cặp thử nhiễu.
- **Kết quả:** 36 kiểm thử schema/tài liệu đạt. Hai ví dụ multi-intent hợp lệ.
  Giữ nguyên source runtime và JSONL cũ; JSONL cũ cần bổ sung evaluation_plan
  trước khi dùng với hợp đồng mới. Chưa chạy inference hoặc judge.

## Gom schema độc lập — 2026-10-28

- **Mục tiêu:** Mở một file là đọc được toàn bộ hợp đồng dữ liệu.
- **Thực hiện:** Gom về golden, prediction, evaluation; bỏ ba schema tham chiếu
  ngoài, giữ hai ví dụ JSON; thêm kiểm thử đồng bộ định nghĩa được nhúng.
- **Kết quả:** 28 kiểm thử schema/tài liệu đạt. Không sửa runtime hoặc dữ liệu cũ.

## Chuẩn hóa schema RAG/retrieval v3 — 2026-10-28

- **Mục tiêu:** Thống nhất hợp đồng mới, bỏ tương thích schema đầu ra cũ.
- **Thực hiện:** Dùng chung envelope prediction/case-score và golden qua $ref;
  relevance nhị phân, metric có trạng thái, hỗ trợ retrieval-only và no-answer.
  Theo phạm vi người dùng chốt: chỉ schema, kiểm thử và tài liệu; runtime giữ nguyên.
- **Kết quả:** 25 kiểm thử schema/tài liệu đạt, 3.850 mẫu golden hợp lệ.
  Ví dụ JSON là fixture tổng hợp. Collector/scorer chưa hỗ trợ v3; kiểm tra
  liên kết ID/hash/rank xuyên trường cần validator ngữ nghĩa khi triển khai runtime.

## Siết schema evaluation — 2026-10-28

- **Mục tiêu:** Sửa ràng buộc evaluation, giữ nguyên dữ liệu và artifact JSON/JSONL.
- **Thực hiện:** Đồng bộ golden nhúng, cho phép metric tùy chọn và mở rộng,
  ràng buộc trạng thái thực thi với actual_output/partial_output. Giữ bộ xuất hiện tại.
- **Kết quả:** 15 kiểm thử schema đạt; đầu ra evaluator thông thường vẫn hợp lệ.
  Artifact cũ vi phạm ràng buộc mới bị từ chối, không được tự sửa.

## Tách image web CPU và QLoRA GPU - 2026-10-27

### Mục tiêu

Giảm dung lượng runtime Docker mặc định và tránh mang dependency CUDA,
training khi chỉ chạy Base/RAG qua Ollama.

### Thực hiện

- Tách target web CPU và target QLoRA GPU, config và profile Compose tương ứng.
- Sinh lock CPU bằng resolver và giữ volume model/cache hiện có.

### Kết quả

Đã hoàn tất. Image mặc định giảm từ 12,8 GB xuống 2,03 GB, không
chứa CUDA/PEFT/bitsandbytes; Base và RAG streaming đều trả `success` trên
container healthy. Image GPU 12,8 GB giữ riêng QLoRA và đã xác nhận RTX 4050,
CUDA 12.8, PEFT/bitsandbytes. Đã thu hồi 32,01 GB BuildKit cache, không xóa
image runtime hay volume model/cache. Toàn bộ 249 test, Ruff, compileall,
Compose default/GPU và `git diff --check` đều đạt; 22 test tùy chọn bị skip.

## Streaming phản hồi LLM trên web - 2026-10-27

### Mục tiêu

Hiển thị phản hồi dần theo quá trình sinh token thay vì chờ toàn bộ văn bản.

### Thực hiện

- Bổ sung luồng streaming từ provider qua API đến giao diện web.
- Giữ nguyên hợp đồng `/api/chat` cho evaluation và client hiện có.

### Kết quả

Đã triển khai streaming qua Ollama, OpenAI-compatible và Transformers cục bộ;
web hiển thị token ngay khi nhận. Đã kiểm chứng 249 test, Ruff, compileall,
`git diff --check`, build/recreate container và API `qwen-base` thật. Lần gọi đã warm
phát token đầu sau 0,300 giây, hoàn tất sau 0,486 giây với 4 sự kiện token;
22 test dependency tùy chọn bị skip. Chưa thao tác xác minh trên trình duyệt thật.

## Intent classifier cho routing - 2026-10-27

### Mục tiêu

Giảm lượt gọi Qwen chỉ để phân loại intent nhưng vẫn giữ khả năng xử lý
follow-up, mixed, ambiguous và rollback an toàn.

### Thực hiện

- Thêm backend `llm`, `fasttext`, `hybrid` và artifact FastText có metadata/hash.
- Thêm dữ liệu contract, lệnh train/evaluate, diagnostics và fallback về Qwen.

### Kết quả

Đã triển khai backend, CLI, artifact validation, Docker packaging và diagnostics;
backend mặc định vẫn là `llm`. Đã kiểm chứng model FastText thật và regression
offline; quality gate và API latency chưa được xác nhận vì chưa có dataset routing
độc lập đã gán nhãn.

## Đưa trực tiếp top 5 retrieval vào LLM - 2026-10-26

### Mục tiêu

Gỡ bước rerank khỏi luồng RAG online và đưa trực tiếp năm kết quả FAISS đứng đầu
vào prompt của LLM.

### Thực hiện

- Loại cấu hình và lời gọi reranker khỏi runtime RAG.
- Đồng bộ profile host/Docker, giao diện quan sát context và kiểm thử liên quan.

### Kết quả

Đã chuyển runtime sang FAISS top 5 trực tiếp và loại cấu hình/module reranker
online. Đã kiểm chứng 36 test routing, 9 test server, 1 test UI, toàn bộ 235 test,
schema hai profile, Ruff, compileall và `git diff --check`; 21 test dependency tùy
chọn bị skip. Chưa xác minh API/container hoặc chất lượng câu trả lời thực vì
Docker daemon không hoạt động và host thiếu FAISS/model runtime.

## Rút gọn evidence có cấu trúc vượt ngân sách - 2026-10-25

### Mục tiêu

Không loại toàn bộ bảng hoặc giá trị JSON chỉ vì vượt `max_chunk_tokens`; giữ
phần bằng chứng hợp lệ trong prompt mà không cắt hỏng cấu trúc.

### Thực hiện

- Rút gọn bảng Markdown/HTML theo hàng hoàn chỉnh và JSON theo field/phần tử.
- Không thay đổi scalar hoặc giá trị trong ô; giữ giới hạn từng chunk, tổng
  context và trace phần nội dung thực tế đã dùng.

### Kết quả

Đã kiểm chứng bằng 11 test evidence chuyên biệt, full suite 238 test, Ruff,
compileall và `git diff --check`; 21 test dependency tùy chọn bị skip. Chưa chạy
tokenizer Qwen thật hoặc API generation vì môi trường Python hiện thiếu
Transformers/FAISS.

## Tách ngân sách context cho routing - 2026-10-25

### Mục tiêu

Giảm chi phí context và giới hạn đầu ra của lần gọi routing mà không thay đổi
ngân sách sinh câu trả lời.

### Thực hiện

- Thêm `llm.routing_num_ctx` và `llm.routing_num_predict`.
- Dùng ngân sách riêng cho payload và kiểm tra context của routing.
- Kiểm chứng cấu hình, hành vi routing và regression.

### Kết quả

Đã triển khai và kiểm chứng bằng 36 test routing, full suite 234 test và Ruff.
Chưa đo latency thực tế vì máy hiện không có Ollama hoặc Docker runtime hoạt động.

## Chuẩn hóa hồ sơ vận hành - 2026-10-25

### Mục tiêu

Giữ tài liệu triển khai ngắn gọn và chỉ cập nhật khi chỉnh sửa quan trọng ảnh
hưởng hệ thống hoặc vận hành.

### Thực hiện

- Đổi điều kiện kích hoạt `vigovbot-task-journal`.
- Chuẩn hóa hồ sơ theo `Mục tiêu - Thực hiện - Kết quả`.
- Hợp nhất lịch sử cũ, loại yêu cầu báo cáo, dọn dẹp và chỉnh sửa nhỏ.

### Kết quả

Hoàn tất ngày 2026-10-25.


## 2026-10-27 — Truy xuất follow-up theo mã thủ tục

### Mục tiêu

Bỏ embedding khi follow-up có thủ tục và phần dữ liệu xác định.

### Thực hiện

Triển khai truy xuất SQLite, ngữ cảnh riêng theo model/hội thoại và fallback có giới hạn nguồn.

### Kết quả

Hoàn tất mã nguồn, kiểm tra hồi quy và phép đo cục bộ; chưa restart web đang chạy. Chi tiết tại `outputs/verification/follow-up/report.md`.


## 2026-10-27 — Hỏi lại theo metadata thủ tục

- **Mục tiêu:** Xác định đúng thủ tục và nội dung cần tra cứu trước khi trả lời.
- **Thực hiện:** Tích hợp danh sách thủ tục/section từ SQLite, lựa chọn nhiều lượt và context riêng theo model vào RAG/API/web.
- **Kết quả:** Hoàn tất mã nguồn; 123 test Python và 2 test JavaScript đạt, có HTTP thường → streaming giả lập và kiểm tra SQLite thực tế. Chưa restart backend hoặc xác minh model/trình duyệt thật.


## 2026-10-27 — Giữ thủ tục khi chọn dòng nội dung và hỏi nối tiếp

- **Mục tiêu:** Sửa lỗi sao chép “4. Cách thức nộp, thời hạn và phí” làm mất thủ tục đã xác định, và giữ mã cho câu hỏi hồ sơ tiếp theo.
- **Thực hiện:** Đối chiếu số kèm nhãn với danh sách hiện tại; xác nhận mã từ context truy hồi trước khi giải quyết câu nối tiếp; phục hồi danh sách qua lỗi không tìm thấy do parser cũ.
- **Kết quả:** 103 test Python liên quan và 2 test JavaScript đạt. Backend đã restart; Qwen thật qua API thường/streaming giữ mã 1.000894 khi chọn dòng phí rồi hỏi hồ sơ, lượt hồ sơ dùng procedure_direct/required_documents.


## 2026-10-27 — Chọn nguyên dòng thủ tục có mã và cấp thực hiện

- **Mục tiêu:** Không lặp danh sách thủ tục khi người dùng sao chép nguyên lựa chọn, gồm mã và cấp thực hiện.
- **Thực hiện:** Dùng chung nhãn hiển thị/đối chiếu lựa chọn; phân biệt metadata mô tả lựa chọn với mục tiêu hỏi, giữ mục tiêu đã có.
- **Kết quả:** 105 test Python liên quan và 2 test JavaScript đạt. Backend đã restart; API thật xác nhận dòng 5 chọn mã 1.000180 và dòng 1 chọn mã 2.000037, chuyển sang section_required, không gọi lại router.


## 2026-10-27 — Phân biệt hỏi danh sách thủ tục với chọn tên chính xác

- **Mục tiêu:** Câu “Các thủ tục cấp lại chứng chỉ kiểm định viên” phải đưa các biến thể để chọn thay vì tự chốt mã 2.000066.
- **Thực hiện:** Phát hiện yêu cầu danh sách/số nhiều, mở rộng tên khớp sang biến thể dài hơn trong catalog trước bước chọn section; giữ ưu tiên mã cụ thể và mục tiêu đã rõ.
- **Kết quả:** 106 test Python liên quan và 2 test JavaScript đạt. Backend đã restart; API thật trả procedure_required với năm ứng viên và more=true; chọn mục 2 chuyển section_required cho mã 1.000187.


## 2026-10-27 — Streaming early exit cho LLM router

- **Mục tiêu:** Trả sớm nhánh ngoài phạm vi/làm rõ trên API streaming.
- **Thực hiện:** Đọc prefix scope/relation qua nhiều chunk, dừng sinh router khi nhãn kết thúc được xác định; đóng HTTP stream hoặc dừng/join worker Transformers. Giữ đối chiếu metadata trước câu làm rõ, dùng câu hỏi mặc định khi bỏ phần clarification của JSON. Gửi token kết quả trước model_result; API thường vẫn chờ JSON đầy đủ.
- **Kết quả:** 90 test routing/provider/server/clarification/documentation đạt; Ruff và compileall đạt. Test provider giả lập xác nhận không đọc phần đuôi JSON và đóng kết nối. Chưa kiểm chứng model thật hoặc hủy sinh trên GPU; Docker daemon chưa chạy.


## 2026-10-27 — Routing bốn nhóm nhãn và menu theo trạng thái

- **Mục tiêu:** Triển khai router base độc lập, chọn menu trực tiếp, section đa nhãn và nhiều thủ tục.
- **Thực hiện:** Thêm hợp đồng routing v2, router base độc lập, menu có trạng thái ký, section đa nhãn, truy hồi riêng từng thủ tục, nút chọn và kiểm thử hồi quy.
- **Kết quả:** 303 ca đạt, 22 ca bỏ qua trong 325 test; Ruff, compileall và diff check đạt. API Qwen thật xác nhận section của mã 1.000894, trạng thái chọn chứng chỉ và tìm kiếm catalog đều đúng; “thuê đất” được giữ trong phạm vi, “thành lập trường” chỉ trả ứng viên giáo dục. Chưa thao tác trình duyệt thật do không có browser kết nối. Không thay đổi golden, checkpoint hoặc chỉ mục.
## 2026-10-28 - Công khai schema Golden Dataset và Evaluation v2

- **Mục tiêu:** Cung cấp schema độc lập, đầy đủ trường cho dataset Golden và kết quả evaluation theo từng case.
- **Thực hiện:** Thêm `schema/golden_dataset.schema.json` và `schema/evaluation_case.schema.json`; khai báo trực tiếp cấu trúc Golden, execution output, các nhóm metric, provenance và trạng thái chấm điểm, không phụ thuộc schema ngoài thư mục.
- **Kết quả:** Hoàn tất; hai schema hợp lệ theo JSON Schema Draft 2020-12, 3.850 dòng Golden và một evaluation record sinh bởi code hiện tại đều validate thành công.


## 2026-10-29 — Sửa xác định thủ tục trước truy xuất

- **Mục tiêu:** Không bỏ tài liệu đúng khi tên router thiếu tiền tố Thủ tục.
- **Thực hiện:** Tách xác định mã từ câu hỏi/tên khỏi quyết định mở menu; bổ sung kiểm thử kết hôn và đối chứng API local.
- **Kết quả:** 125 kiểm thử liên quan, Ruff và compileall đạt. Web local đã nạp bản sửa; hai câu nguyên văn qua API streaming lấy đúng mã 1.000894: phí 1 đoạn, pháp lý 4 đoạn trong lượt hỏi tiếp. Chưa kiểm tra trực quan trình duyệt hoặc độ đầy đủ của câu trả lời sinh; chưa tái hiện trạng thái gây chọn nhầm 1.010998 ban đầu.


## 2026-10-29 — Tích hợp PhoBERT routing

- **Mục tiêu:** Dùng checkpoint PhoBERT bốn head thay router LLM và ghi đè section bằng từ khóa trong cấu hình vận hành.
- **Thực hiện:** Kiểm tra bundle, giữ PyVi/128 token/ngưỡng metadata; tích hợp định danh thủ tục bằng corpus và state, kiểm thử offline rồi API local. Không sửa checkpoint hoặc tạo lại index.
- **Kết quả:** Hoàn tất trên web local. 35 checksum đạt; adapter khớp token và xác suất script gốc trên 7 ca. Image web đã build/recreate, identity công bố backend/hash PhoBERT; API thật trả đúng phí 1 đoạn và căn cứ pháp lý 4 đoạn của mã 1.000894, ngoài phạm vi dừng trước retrieval. Tên thủ tục bị head phạm vi gán sai được catalog xác nhận, mở menu văn bản; nhập số phí trả đúng nguồn mà không chạy lại classifier. Bộ runtime/routing trong image đạt 146 test, 2 skipped; 7 test cấu hình đạt. Full host đạt 383 test, 22 skipped. Full suite trong image inference không áp dụng vì thiếu dependency evaluation và chỉ có một adapter QLoRA trong workspace. Chưa kiểm tra trực quan trình duyệt; checkpoint gán sai head trộn thủ tục cho một câu đối chứng nên không tuyên bố độ chính xác tổng thể.

## 2026-10-29 — Không mở menu khi câu hỏi cụ thể thiếu nhãn section

- **Mục tiêu:** Trả lời câu hỏi “đối tượng thực hiện” của thủ tục 3.000622 dù PhoBERT không có nhãn riêng và không vượt ngưỡng section.
- **Thực hiện:** Cho phép tìm toàn bộ section khi mã thủ tục là duy nhất và câu hỏi không phải tên/mã trần; giữ nguyên output checkpoint và menu cho truy vấn chỉ có danh tính.
- **Kết quả:** Hoàn tất trên web local; API thật trả đúng đáp án và nguồn `metadata_identity` của 3.000622. 52 test liên quan và kiểm tra tĩnh đạt.

## 2026-10-29 — Chuẩn hóa taxonomy chunking theo 11 nhãn PhoBERT

- **Mục tiêu:** Tách phí, thời hạn, cách nộp và kết quả thành metadata section độc lập để lọc retrieval chính xác.
- **Thực hiện:** Sửa chunker/config/schema routing, thêm projection bảng có fail-safe và fallback chỉ đọc cho corpus legacy.
- **Kết quả:** Hoàn tất source và hồi quy; 388 test đạt, 22 skipped. Mẫu thật 3.000622 sinh đúng `submission_method`, `processing_time`, `fee`, `result`. Chưa thay artifact runtime hoặc đo tuyên bố giảm 60–70% token.

## 2026-10-29 — Gating catalog override theo xác suất

- **Mục tiêu:** Giảm false positive khi câu ngoài lề chỉ nhắc tên/mã thủ tục.
- **Thực hiện:** Dùng band `[0,50; 0,85)` cho catalog override và ghi toàn bộ arbitration vào trace.
- **Kết quả:** Hoàn tất source; 80 test routing đạt. Ngưỡng là policy cấu hình cứng theo yêu cầu, chưa được calibration bằng benchmark.

## 2026-10-29 — Curated alias và confirmation menu phòng thủ

- **Mục tiêu:** Nhận cụm tên thủ tục rút gọn nhưng không tự chọn semantic candidate hoặc truy xuất khi scope chưa được xác nhận.
- **Thực hiện:** Alias kiểm duyệt được xác nhận trực tiếp; các ca khác dùng BM25/cosine, qualifier penalty, giới hạn sáu từ, score 0,70 và margin 0,08 để quyết định có mở menu hay không.
- **Kết quả:** Hoàn tất trên web local; 394 test đạt, 22 skipped. Alias “đổi bằng lái xe máy” trỏ đúng 1.115978 và không retrieval. “Làm hộ chiếu” bị giữ ngoài phạm vi do margin không đạt, chứng minh gate không mở menu mơ hồ.

## 2026-10-29 — Fallback chọn lọc cho MIXED_SCOPE

- **Mục tiêu:** Xử lý câu mixed có liên từ tự nhiên mà bộ tách dấu câu hiện tại không phân đoạn được.
- **Thực hiện:** Chỉ gọi LLM khi PhoBERT đã phân loại `MIXED_SCOPE`, regex chỉ còn một mảnh và không tìm được phần hỗ trợ; đoạn trích phải giữ mã/qualifier rồi được PhoBERT phân loại lại trước retrieval. Nhiều mảnh hỗ trợ vẫn hỏi lại để không làm rơi ý.
- **Kết quả:** Hoàn tất và restart web local. 401 test đạt, 22 skipped; 73 test routing liên quan đạt, Ruff/compileall/diff check đạt. API thật cho “Phí đăng ký kết hôn, tiện thể cho hỏi cách nấu phở” lấy đúng mã 1.000894, trả `partial`, 1 nguồn, rewriter 11,10 giây; câu ngoài phạm vi không vào nhánh này. Tỷ lệ MIXED_SCOPE 3–7% chưa được đo trên dữ liệu thật.

## 2026-10-30 - Đồng bộ Dataset và Evaluation v3.2

- **Mục tiêu:** Dùng trực tiếp split train/test của Dataset v3 và thống nhất Golden, prediction, case-score, summary với collector/scorer canonical.
- **Thực hiện:** Chuyển resolver, action/architecture, trace prompt, collector/scorer end-to-end và retrieval-only sang hợp đồng v3.2; thêm schema summary, validator split và giữ đọc layout Golden legacy.
- **Kết quả:** Dataset 7.100 case hợp lệ, train/test 4.258/2.838, 4 case loại có lý do, không trùng ID hoặc nhóm `(domain, standalone_query)`. Prediction, case-score và summary của smoke RAG thật đều pass schema; web healthy sau restart. Full suite đạt 389 test, bỏ qua 21 test phụ thuộc tùy chọn; Ruff, compileall và diff check đạt.

## 2026-10-30 - Khôi phục định danh cho follow-up không có signed state

- **Mục tiêu:** Cho phép history tham chiếu chứa đúng một thủ tục đã xác minh tiếp tục vào retrieval mà không làm yếu cơ chế bảo vệ menu và lựa chọn số.
- **Thực hiện:** Khôi phục tối đa một mã/tên/alias có trong catalog từ lượt `user` gần nhất; truyền định danh đó cho router và retrieval nhưng không phục hồi menu từ văn bản. Signed state hợp lệ vẫn ưu tiên; mã lạ, nhiều thủ tục, assistant-only và lựa chọn số đều dừng an toàn.
- **Kết quả:** Case tương đương `GOLDEN_V3_000984` đi `rag_search`, chọn đúng `1.116405` và `metadata_identity`. Full suite đạt 395 test, 21 skipped; 95 test conversation/server liên quan, Ruff, compileall và diff check đạt.

## 2026-10-30 - Hoàn thiện chấm routing và cohort cho Evaluation v3.2

- **Mục tiêu:** Đảm bảo smoke RAG theo schema mới lưu được quyết định route và báo cáo riêng follow-up/new-question.
- **Thực hiện:** Thêm `execution.routing` vào prediction/case-score, chuẩn hóa route runtime sang nhãn Golden, đưa `route_accuracy` vào nhóm routing và tổng hợp metric theo `turn_type` trong summary.
- **Kết quả:** Schema prediction/case-score/summary, collector và scorer đã đồng bộ; routing được chấm bằng `route_accuracy`, summary tách cohort `turn_type:follow_up` và `turn_type:new_question`. Collector đã đọc đúng `included_text` là context thực tế sau cắt ngân sách token. Run smoke được resume và chấm lại với 10/10 prediction thành công, gồm 5/5 follow-up và 5/5 new-question.

## 2026-10-30 - Hợp nhất extended metrics vào Evaluation v3.2

- **Mục tiêu:** Chấm lại prediction đã lưu bằng lexical, embedding và BERTScore mà không inference lại, đồng thời đưa điểm vào case-score, summary và report chính.
- **Thực hiện:** Bổ sung `--rescore`, tính metric từng case, hợp nhất supplemental theo hash Golden/prediction và thay thế đồng bộ các artifact điểm qua thư mục tạm.
- **Kết quả:** Luồng merge/rescore và schema đạt hồi quy; smoke thực tế tái chấm 10/10 case, giữ nguyên SHA-256 của `predictions.jsonl`. Dependency BERTScore/sentence-transformers đã cài và `pip check` đạt; trọng số metric thật chưa tải/chạy.

## 2026-10-30 - Hiệu chỉnh section rõ ràng khi PhoBERT dự đoán sai

- **Mục tiêu:** Giữ đúng thủ tục trong hội thoại nhưng chuyển retrieval sang mục người dùng nêu rõ như trình tự hoặc căn cứ pháp lý.
- **Thực hiện:** Cho từ khóa section rõ ràng hiệu chỉnh nhãn section của PhoBERT với một request trong phạm vi; không thay đổi scope, thủ tục hoặc mixed-procedure. Bổ sung trace và hồi quy cho chuỗi hỏi đăng ký kết hôn.
- **Kết quả:** Hoàn tất source và runtime local. API thật giữ mã `1.000894`, lần lượt truy xuất `required_documents`, `procedure_step` và `legal_basis` theo ba câu hỏi nối tiếp.
## 2026-10-30 - Gom metadata các thủ tục trùng tên trong Dataset v3

- **Mục tiêu:** Tạo từng thư mục cho mỗi nhóm tên thủ tục trùng trong Dataset v3 và đặt metadata đầy đủ của các mã cùng tên cạnh nhau để kiểm duyệt định danh.
- **Thực hiện:** Sinh dữ liệu dẫn xuất từ `golden_all.jsonl` và SQLite metadata runtime; giữ nguyên Golden, split train/test và corpus nguồn.
- **Kết quả:** Hoàn tất 46 nhóm, 168 mã, 5.768 chunk metadata và 168 PDF; manifest tổng và từng nhóm đã được đối chiếu không thiếu file, nhóm hoặc sai mã; checksum nguồn và hướng dẫn sử dụng đã được bổ sung.
# Lọc bộ case cần predict lại - 2026-11-03

- **Mục tiêu:** Tách riêng các case cần predict lại theo đúng Model A và Model B, không gắn với quy trình judge.
- **Thực hiện:** Lọc theo ba dấu hiệu đã xác nhận: HTTP 502, `finish_reason=length` và output đúng 600 ký tự nhưng không kết thúc hoàn chỉnh; trích nguyên vẹn case từ `test_rag_pa1.jsonl` thành bốn file JSON theo model.
- **Kết quả:** Hoàn tất bốn file tại `Data/dataset_v3/prediction_retry/`: `qwen-rag-qlora` 36 case, `qwen-rag` 50 case, `qwen-base` 74 case và `qwen-qlora` 0 case.

## Pipeline RAG-SFT tách biệt - 2026-11-03

- **Mục tiêu:** Huấn luyện QLoRA theo đúng hợp đồng prompt và output của RAG, đồng thời có cấu hình chấm tách biệt với model QLoRA hiện hành.
- **Thực hiện:** Mở rộng schema `system + user/assistant`, thêm converter Golden sang structured RAG-SFT, profile train 16k và profile serving/evaluation dùng model `qwen-qlora-rag-sft:latest`.
- **Kết quả:** Source, artifact dẫn xuất và kiểm chứng được cập nhật trong cùng thay đổi; full train, merge model và benchmark GPU chưa được chạy.

## Lọc data leak trước khi train/chấm RAG - 2026-11-03

- **Mục tiêu:** Không để nội dung train/validation trùng thủ tục hoặc bằng chứng với PA1/PA2 làm sai lệch kết quả test.
- **Thực hiện:** Thêm bộ lọc procedure/content-disjoint, giữ nguyên nguồn/test và xuất danh sách case bị loại kèm lý do.
- **Kết quả:** Loại 68/1.931 train và 41/827 validation; bộ sạch còn 1.863/786 case, các hậu kiểm leak mạnh đều bằng 0.

## 2026-11-06 - Khắc phục lỗi xác nhận từ báo cáo đánh giá toàn diện

- **Mục tiêu:** Xác minh báo cáo chưa commit và sửa các lỗi runtime có bằng chứng, không tự thay đổi các policy kiến trúc hoặc huấn luyện.
- **Thực hiện:** Tối ưu fingerprint mã nguồn nhưng vẫn phát hiện thay đổi nóng ở CLI; cache source identity theo vòng đời server; siết matching từ khóa trình bày theo biên từ; sửa parser token JSON cho cặp surrogate Unicode; thống nhất fold discovery/routing; bỏ chuẩn hóa max-abs dư thừa trước L2; bổ sung hồi quy tập trung.
- **Kết quả:** Các nhóm 37 test sửa lỗi ban đầu, 121 test fold/routing, 31 test fingerprint/server và 130 test retrieval/routing đều đạt; Ruff và compileall đạt. Full suite chạy 458 test, còn 1 failure và 5 error độc lập với thay đổi (catalog skill, fixture cấu hình/Torch, socket sandbox và SQLite cleanup trên Python 3.14).

# Tương thích chunk trình tự bị gắn nhãn `other` - 2026-11-08

- **Mục tiêu:** Truy xuất đúng trình tự thực hiện khi corpus cũ chứa nội dung “Bước N” nhưng metadata gắn `section_type=other`.
- **Thực hiện:** Bổ sung fallback theo nội dung chỉ cho truy vấn `procedure_step`; không mở rộng toàn bộ chunk `other` và giữ khóa mã thủ tục.
- **Kết quả:** Hoàn tất. 104 test routing/retrieval đạt; cả `/api/chat` và `/api/chat/stream` thật nhận diện `1.000047`, route `NEW/PROCEDURE`, lấy duy nhất chunk bước thực hiện và trả `answer/sufficient`.

# Phân biệt cách thực hiện và trình tự thực hiện - 2026-11-08

- **Mục tiêu:** Không để câu hỏi “Cách thực hiện” ở lượt nối tiếp truy xuất nhầm các bước của “Trình tự thực hiện”.
- **Thực hiện:** Thêm nhận diện xác định cho “cách thực hiện” và “cách thức thực hiện”, ưu tiên `SUBMISSION_METHOD`; kiểm tra hậu sinh đủ các hàng hình thức và dùng nguyên bảng evidence khi model chỉ lặp tiêu đề; thêm alias kiểm duyệt “thủ tục kết hôn”/“kết hôn” cho mã `1.000894`.
- **Kết quả:** Hoàn tất. 154 test alias/routing/prompt/generation đạt; câu “Cách thực hiện của thủ tục kết hôn là gì” qua `/api/chat/stream` dùng `procedure_direct`, chỉ lấy mã `1.000894`/`submission_deadline_fee` và trả bảng Markdown đủ Trực tuyến/Qua bưu điện/Trực tiếp, thời hạn 1 ngày và miễn phí.

## Giữ câu hỏi và định danh thủ tục trong RAG v2 · 2026-12-05

- **Mục tiêu:** Tránh gán sai thủ tục khi hỏi một mục hoặc khi mã đứng cuối câu.
- **Thực hiện:** Giữ câu hỏi gốc khi cập nhật mục, nhận mã trước dấu chấm kết câu và dùng kết quả semantic trực tiếp khi catalog chưa xác định được thủ tục.
- **Kết quả:** 135 kiểm thử đạt, một ca bỏ qua trong năm nhóm routing và retrieval. Các ca hồi quy kiểm tra cả chi tiết bước trong prompt và việc giữ nhánh semantic khi tên chỉ trùng một phần.
