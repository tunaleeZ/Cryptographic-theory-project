# PROMPT CHO CODING AGENT – BÀI TẬP LỚN LẬP TRÌNH MẬT MÃ

## 1. Vai trò và nhiệm vụ

Bạn là Coding Agent có chuyên môn về Python, thuật toán, mật mã học và kiểm thử phần mềm.

Hãy đọc kỹ tài liệu đề bài **`BÀI TẬP LỚN LTMM HK20261.pdf`** trong workspace và triển khai đầy đủ phần mềm mô phỏng các hệ mật mã khóa đối xứng truyền thống và hiện đại (DES & AES) theo đúng yêu cầu trong tài liệu.

**Phạm vi công việc hiện tại: chỉ triển khai chương trình, kiểm thử, README và quản lý Git. Chưa viết báo cáo học thuật hoặc báo cáo PDF.**

Không được bỏ qua yêu cầu trong PDF. Nếu có điểm chưa rõ, hãy nêu vấn đề, phân tích cách hiểu và hỏi người dùng khi quyết định đó ảnh hưởng đáng kể đến thiết kế. Không tự ý đơn giản hóa thuật toán hoặc thay thuật toán thật bằng kết quả giả lập.

## 2. Yêu cầu kỹ thuật chung

- Ngôn ngữ: **Python 3**.
- Tự cài đặt logic của tất cả thuật toán được yêu cầu.
- **Không sử dụng thư viện mật mã có sẵn** như PyCryptodome, `cryptography` hoặc thư viện khác cung cấp sẵn DES, AES hay các thuật toán mật mã cần triển khai.
- Có thể sử dụng thư viện Python tiêu chuẩn cho xử lý chuỗi, cấu trúc dữ liệu, toán học cơ bản, CLI và quản lý kiểm thử.
- Có thể dùng `pytest` cho kiểm thử tự động.
- Không hardcode ciphertext hoặc plaintext đầu ra để làm cho test có vẻ đúng.
- Tách biệt phần thuật toán, giao diện, minh họa từng bước và kiểm thử.
- Code phải có chú thích bằng tiếng Việt hoặc tiếng Anh rõ ràng tại **mỗi phần logic quan trọng**: mục đích hàm, đầu vào/đầu ra, công thức, các bước biến đổi, điều kiện kiểm tra và trường hợp ngoại lệ.
- Đặt tên biến/hàm dễ hiểu, nhất quán; tránh hàm quá dài và tránh lặp code.
- Kiểm tra dữ liệu đầu vào và thông báo lỗi dễ hiểu; không để chương trình crash do dữ liệu người dùng nhập sai.

## 3. Yêu cầu bắt buộc về hiển thị trực quan từng bước

Đây là yêu cầu quan trọng, áp dụng cho toàn bộ các bài và thuật toán, không chỉ in kết quả cuối cùng.

Khi chạy chức năng minh họa hoặc test case, chương trình phải hiển thị tiến trình thực hiện theo từng bước, theo cách sinh viên có thể quan sát và giải thích được.

Ví dụ với một phép mã hóa thay thế:

```text
==================================================
DEMO: SHIFT CIPHER – ENCRYPTION
==================================================
Plaintext : ABC
Key       : 3
Alphabet  : Z26

Bước 1: Nhập dữ liệu
  Plaintext = ABC
  Key = 3
  Modulus = 26

Bước 2: Duyệt từng ký tự trong plaintext
  Ký tự A: x = 0
  Ký tự B: x = 1
  Ký tự C: x = 2

Bước 3: Tính giá trị mã hóa
  E(x) = (x + K) mod 26
  A: (0 + 3) mod 26 = 3 -> D
  B: (1 + 3) mod 26 = 4 -> E
  C: (2 + 3) mod 26 = 5 -> F

Bước 4: Ghép các ký tự kết quả
  Ciphertext = DEF

Kết quả: PASS
==================================================
```

Yêu cầu cụ thể:

1. Có chế độ **Demo/Trace** để chạy một ví dụ và in ra từng bước.
2. Mỗi thuật toán cần hiển thị các bước phù hợp với bản chất của thuật toán; không dùng một mẫu log chung chung cho tất cả.
3. Với phép toán lặp, hiển thị các giá trị trung gian quan trọng. Ví dụ:
   - Euclid mở rộng: từng vòng chia lấy dư và cập nhật hệ số.
   - Nghịch đảo modulo: gcd và hệ số Bézout dẫn đến nghịch đảo.
   - Hill: chia plaintext thành block, đổi ký tự thành số, nhân ma trận, modulo 26, đổi ngược thành ký tự.
   - Vigenere/Autokey: key stream, giá trị từng ký tự và phép tính modulo.
   - Rail Fence: đường zigzag và nội dung từng rail.
   - Columnar Transposition: bảng ký tự, thứ tự đọc cột và inverse key.
   - Frequency Analysis: bảng đếm/tần suất, khóa hoặc ứng viên được đề xuất và cách xếp hạng.
   - Brute-force: số khóa đã thử, các khóa/ứng viên và kết quả đánh giá; có thể giới hạn số dòng hiển thị nhưng phải ghi rõ giới hạn.
   - Kasiski: các chuỗi lặp, vị trí, khoảng cách, GCD và độ dài khóa ứng viên.
   - DES: IP, chia L/R, từng vòng Feistel, Expansion, XOR, S-box, P-box, swap và FP. Có thể có chế độ chi tiết và chế độ tóm tắt để tránh output quá dài.
   - AES-128: State ban đầu, AddRoundKey, từng phép SubBytes, ShiftRows, MixColumns, round key và trạng thái sau mỗi vòng. Có thể có chế độ chi tiết và chế độ tóm tắt.
4. Nội dung trace phải phản ánh **đúng phép tính thực tế được chương trình thực hiện**. Không được viết log minh họa tách rời hoặc tự tạo kết quả không liên quan đến hàm thuật toán.
5. Nên thiết kế các hàm thuật toán có tùy chọn `trace`/`verbose` hoặc cơ chế callback/logger để vừa tái sử dụng được trong CLI vừa kiểm thử được.
6. Khi chạy test tự động, test phải kiểm tra kết quả. Khi chạy demo, chương trình phải hiển thị trace dễ đọc cho người dùng.
7. Mỗi bài phải có ít nhất một ví dụ chạy thành công và một ví dụ đầu vào lỗi phù hợp. Đặc biệt phải có trường hợp khóa/ma trận **không khả nghịch**, chương trình từ chối xử lý và hiển thị lý do.

Không được chỉ chụp hoặc in kết quả cuối cùng rồi tuyên bố đã minh họa từng bước.

## 4. Nội dung phải triển khai theo đề bài

### Bài 1 – Thư viện toán học mật mã nền tảng

#### 4.1. Thuật toán Euclid mở rộng

Triển khai:

- Hàm tính `gcd(a, n)`.
- Thuật toán Euclid mở rộng tìm `x`, `y` sao cho `a*x + n*y = gcd(a,n)`.
- Hàm tìm nghịch đảo nhân `a^(-1) mod n`.
- Nếu `gcd(a,n) != 1`, phải báo không tồn tại nghịch đảo.

Không sử dụng `pow(a, -1, n)` để thay thế thuật toán tự cài đặt.

Trace phải hiển thị từng vòng lặp, phép chia lấy dư, cập nhật hệ số và kết luận.

#### 4.2. Tập số dư Zn và Zn*

- `Zn = {0, 1, ..., n-1}`.
- `Zn* = {x thuộc Zn | gcd(x,n)=1}`.
- Hiển thị số phần tử của mỗi tập và các phần tử tương ứng.
- Hỗ trợ cộng, trừ, nhân modulo n.
- Phép chia chỉ được thực hiện khi tồn tại nghịch đảo nhân.

#### 4.3. Ma trận trên Z26

Triển khai cho ma trận vuông kích thước m × m:

- Tính định thức.
- Tính ma trận phụ hợp (adjugate).
- Tính nghịch đảo modulo 26.
- Kiểm tra điều kiện khả nghịch:

  `gcd(det(A), 26) = 1`.

- Từ chối nghịch đảo nếu điều kiện không thỏa mãn.

Trace phải hiển thị ma trận đầu vào, định thức, gcd, nghịch đảo định thức (nếu tồn tại), ma trận phụ hợp và ma trận nghịch đảo cuối cùng.

### Bài 2 – Hệ mật mã thay thế (Substitution Ciphers)

#### 4.4. Bảng ánh xạ ký tự

- Z26: `a-z` ↔ `0-25`.
- Z36: `a-z` ↔ `0-25`, `0-9` ↔ `26-35`.
- Có ánh xạ ngược.
- Quy định rõ cách xử lý chữ hoa, khoảng trắng và ký tự ngoài bảng; phải bảo toàn các ký tự được quy định là không mã hóa.

#### 4.5. Shift Cipher

- Mã hóa và giải mã.
- Hỗ trợ Z26 và Z36.
- Hiển thị phép tính cho từng ký tự.

#### 4.6. Multiplicative Cipher

- Dùng khóa `K = 9`.
- Thực hiện trên Z36.
- Mã hóa và giải mã.
- Kiểm tra nghịch đảo của khóa modulo 36.

#### 4.7. Affine Cipher

- Dùng cặp khóa `K1 = 7`, `K2 = 8`.
- Thực hiện trên Z36.
- Mã hóa: `E(x) = (K1*x + K2) mod 36`.
- Giải mã: `D(y) = K1_inverse*(y-K2) mod 36`.
- Tự tính nghịch đảo `K1` bằng module toán học.
- Kiểm tra `gcd(K1,36)=1`.

#### 4.8. Vigenere Cipher

- Mã hóa và giải mã trên Z26.
- Sử dụng key stream tuần hoàn.
- Hiển thị key stream và phép tính theo từng ký tự.
- Bảo toàn khoảng trắng/ký tự ngoài bảng theo quy ước đã chọn.

#### 4.9. Autokey Cipher

- Mã hóa và giải mã.
- Key stream được tạo từ khóa ban đầu kết hợp plaintext.
- Khi giải mã, phải khôi phục plaintext theo thứ tự để tái tạo key stream chính xác.
- Trace phải phân biệt rõ Autokey với Vigenere tuần hoàn.

#### 4.10. Hill Cipher

- Mã hóa theo block kích thước m.
- Hỗ trợ khóa ma trận m × m trên Z26.
- Dùng module ma trận ở Bài 1.
- Chỉ chấp nhận ma trận khi `gcd(det(K),26)=1`.
- Xử lý padding khi độ dài plaintext không chia hết cho m.
- Quy định rõ ký tự padding và cách loại bỏ khi giải mã.
- Từ chối khóa không khả nghịch, hiển thị định thức, gcd và thông báo lỗi.
- Trace từng block: ký tự → số → phép nhân ma trận → modulo 26 → ký tự mã hóa.

### Bài 3 – Hệ mật mã chuyển vị (Transposition Ciphers)

#### 4.11. Rail Fence Cipher

- Mã hóa theo đường zigzag.
- Đọc các ký tự theo hàng.
- Giải mã khôi phục plaintext.
- Cho phép nhập số rail.
- Trace thể hiện vị trí từng ký tự và nội dung từng rail.

#### 4.12. Columnar Transposition

- Dùng khóa hoán vị chuẩn `K = (3, 2, 6, 1, 5, 4)`.
- Ghi plaintext theo hàng, đọc cột theo thứ tự khóa đúng quy ước.
- Tự động tính inverse key.
- Mã hóa và giải mã.
- Xử lý trường hợp bảng không đầy.
- Trace phải hiển thị bảng, thứ tự cột và cách khôi phục.

#### 4.13. Double Transposition

- Thực hiện hai phép chuyển vị liên tiếp.
- Hỗ trợ hai khóa chuyển vị.
- Giải mã bằng hai phép chuyển vị ngược theo thứ tự đảo ngược.
- Trace phải thể hiện kết quả sau lần chuyển vị thứ nhất và thứ hai.

### Bài 4 – Phân tích mật mã (Cryptanalysis)

#### 4.14. Frequency Analysis

Đối với Shift Cipher:

- Thống kê tần suất ký tự ciphertext.
- Sử dụng dữ liệu tần suất tiếng Anh, trong đó đề bài nêu các giá trị ví dụ như E: 12.7%, T: 9.1%, A: 8.2%.
- Xây dựng phương pháp đề xuất khóa và plaintext ứng viên.
- Không khẳng định chắc chắn plaintext chỉ dựa trên một ký tự phổ biến nhất.

Đối với Affine Cipher:

- Giải hệ phương trình tuyến tính đồng dư để tìm `K1`, `K2`.
- Kiểm tra điều kiện khả nghịch của `K1`.
- Hiển thị các cặp ký tự, phương trình và nghiệm ứng viên.

#### 4.15. Brute-force

- Shift Cipher: thử toàn bộ 25 khóa hợp lệ trên Z26.
- Affine Cipher: thử toàn bộ 312 cặp khóa hợp lệ trên Z26.
- Hiển thị số khóa đã thử và danh sách plaintext ứng viên.
- Phân tích khả năng vét cạn Hill Cipher: giải thích không gian khóa tăng theo kích thước ma trận và điều kiện khả nghịch.
- Nếu có demo brute-force Hill, phải giới hạn phạm vi để không gây tiêu tốn tài nguyên quá mức.

#### 4.16. Kasiski Test

- Tìm các đoạn ciphertext lặp lại.
- Xác định vị trí xuất hiện.
- Tính khoảng cách giữa các lần xuất hiện.
- Tính GCD các khoảng cách.
- Đề xuất các độ dài khóa Vigenere.
- Hiển thị dữ liệu trung gian để người dùng hiểu kết luận.

### Bài 5 – Mô phỏng DES

Tự triển khai DES đầy đủ theo cấu trúc Feistel:

- Initial Permutation (IP).
- Final Permutation (FP).
- Expansion P-box: 32 bit → 48 bit.
- XOR với khóa vòng.
- S-box: 48 bit → 32 bit.
- P-box permutation.
- Key schedule: PC-1, dịch vòng C/D, PC-2.
- Đủ 16 vòng Feistel.
- Mã hóa và giải mã; giải mã sử dụng thứ tự khóa vòng đảo ngược.
- Đầu vào/đầu ra hỗ trợ biểu diễn hexadecimal.
- Kiểm tra định dạng và độ dài block/key.

#### DES reduced brute-force

- Triển khai demo vét cạn cho phiên bản DES rút gọn theo phạm vi khóa có thể kiểm soát.
- Phải mô tả rõ phiên bản rút gọn khác DES tiêu chuẩn như thế nào.
- Cho phép cấu hình không gian khóa nhỏ.
- Không chạy brute-force toàn bộ không gian khóa DES-56.
- Thống kê số khóa đã thử và thời gian thực hiện.

Trace DES cần cho phép quan sát IP, L/R, từng vòng, Expansion, XOR, S-box, P-box, swap, khóa vòng và FP. Có thể cung cấp hai mức `summary` và `detailed`, nhưng mức detailed phải đủ thông tin để theo dõi từng phép biến đổi.

### Bài 6 – Mô phỏng AES-128

Tự triển khai AES-128, không gọi thư viện AES có sẵn:

- Biểu diễn block 128 bit thành State 4×4 byte đúng thứ tự AES.
- SubBytes.
- ShiftRows.
- MixColumns trong GF(2^8).
- AddRoundKey.
- Key Expansion tạo 11 round key.
- RotWord, SubWord, Rcon.
- Mã hóa: initial AddRoundKey, 9 vòng đầy đủ, vòng cuối không MixColumns.
- Giải mã: InvSubBytes, InvShiftRows, InvMixColumns và AddRoundKey theo đúng thứ tự.

Sử dụng đa thức bất khả quy `x^8 + x^4 + x^3 + x + 1`.

Trace AES phải hiển thị State trước/sau từng phép biến đổi, round key tương ứng và trạng thái sau từng vòng. Có chế độ summary và detailed.

## 5. Test case và kết quả chạy bắt buộc

Không được chỉ viết test mà không chạy test.

Mỗi bài phải có:
1. Test mã hóa thành công.
2. Test giải mã và xác nhận khôi phục plaintext.
3. Test đầu vào biên.
4. Test đầu vào không hợp lệ.
5. Test khóa không khả nghịch ở những thuật toán có điều kiện khả nghịch.
6. Kết quả chạy thực tế được ghi lại.

Ví dụ bắt buộc về trường hợp lỗi:

- Multiplicative modulo 36: thử khóa không nguyên tố cùng nhau với 36, ví dụ `K=6`; chương trình phải từ chối do `gcd(6,36) != 1`.
- Affine modulo 36: thử `K1=6`; chương trình phải từ chối.
- Hill modulo 26: thử ma trận có định thức không nguyên tố cùng nhau với 26, ví dụ `[[2,0],[0,1]]`; chương trình phải từ chối vì `gcd(det(K),26) != 1`.

Ví dụ test vector bắt buộc:

**DES**
- Key: `133457799BBCDFF1`
- Plaintext: `0123456789ABCDEF`
- Expected ciphertext: `85E813540F0AB405`

**AES-128**
- Key: `000102030405060708090A0B0C0D0E0F`
- Plaintext: `00112233445566778899AABBCCDDEEFF`
- Expected ciphertext: `69C4E0D86A7B0430D8CDB78070B4C55A`

Hai test vector trên phải PASS chính xác. Ngoài ra phải kiểm tra giải mã ciphertext thu được trở lại đúng plaintext ban đầu.

Với mỗi bài, tạo một kịch bản demo có trace dễ đọc. Có thể lưu log test/demo vào thư mục `test_results/` để tiện kiểm tra và sử dụng khi viết báo cáo sau này. Log phải được sinh từ lần chạy chương trình thực tế, không tự viết kết quả giả.

## 6. CLI – giao diện chạy chương trình

Xây dựng CLI tiếng Việt, có menu:

```text
========== CRYPTOGRAPHY PROJECT ==========
1. Bài 1 – Toán học mật mã nền tảng
2. Bài 2 – Mật mã thay thế
3. Bài 3 – Mật mã chuyển vị
4. Bài 4 – Phân tích mật mã
5. Bài 5 – DES
6. Bài 6 – AES-128
7. Chạy toàn bộ test
0. Thoát
```

Mỗi bài có menu con. Người dùng có thể chọn:
- Chạy mã hóa.
- Chạy giải mã.
- Chạy demo có hiển thị từng bước.
- Chạy test case thành công.
- Chạy test case lỗi.
- Quay lại menu trước.

CLI phải kiểm tra dữ liệu nhập, hiển thị lỗi rõ ràng và cho phép người dùng tiếp tục sử dụng sau khi nhập sai.

## 7. Cấu trúc dự án

Tổ chức source code theo module. Có thể điều chỉnh cấu trúc dưới đây nếu có lý do kỹ thuật hợp lý, nhưng không gom toàn bộ dự án vào một file:

```text
Cryptography_Project/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── core/
│   ├── __init__.py
│   ├── modular_arithmetic.py
│   ├── matrix_operations.py
│   └── alphabet_mapping.py
│
├── classical/
│   ├── __init__.py
│   ├── substitution.py
│   ├── vigenere.py
│   ├── autokey.py
│   ├── hill.py
│   └── transposition.py
│
├── cryptanalysis/
│   ├── __init__.py
│   ├── frequency_analysis.py
│   ├── brute_force.py
│   └── kasiski.py
│
├── modern/
│   ├── __init__.py
│   ├── des.py
│   └── aes.py
│
├── interface/
│   ├── __init__.py
│   └── cli.py
│
├── tests/
│   ├── test_modular.py
│   ├── test_matrix.py
│   ├── test_substitution.py
│   ├── test_vigenere.py
│   ├── test_autokey.py
│   ├── test_hill.py
│   ├── test_transposition.py
│   ├── test_cryptanalysis.py
│   ├── test_des.py
│   └── test_aes.py
│
└── test_results/
    └── (các log được sinh từ lần chạy test/demo thực tế)
```

## 8. requirements.txt – quản lý thư viện và phiên bản

Phải tạo `requirements.txt` ở thư mục gốc.

- Liệt kê các thư viện bên thứ ba thực sự được dự án sử dụng.
- Ghi phiên bản cụ thể theo dạng pin version, ví dụ `pytest==X.Y.Z`.
- Không liệt kê thư viện chuẩn Python như `math`, `itertools`, `unittest`, `argparse`.
- Không thêm thư viện không cần thiết.
- Không thêm bất kỳ thư viện mật mã có sẵn nào bị cấm.
- Nếu dự án chỉ dùng `pytest` làm công cụ kiểm thử thì requirements chỉ cần khai báo `pytest` với phiên bản cụ thể.
- Đảm bảo `pip install -r requirements.txt` cài đặt được môi trường.
- README phải hướng dẫn cài requirements.

Nếu cần dùng thêm thư viện, hãy giải thích lý do và pin phiên bản cụ thể.

## 9. README.md – tài liệu hướng dẫn dự án

Tạo README đầy đủ bằng tiếng Việt. README là tài liệu hướng dẫn sử dụng và mô tả yêu cầu dự án, **không phải báo cáo học thuật**.

README phải có các phần:

1. Tên đề tài.
2. Giới thiệu ngắn gọn.
3. Mục tiêu bài tập.
4. Tóm tắt đầy đủ yêu cầu đề bài theo 6 bài:
   - Bài 1: Modular Arithmetic.
   - Bài 2: Substitution Ciphers.
   - Bài 3: Transposition Ciphers.
   - Bài 4: Cryptanalysis.
   - Bài 5: DES.
   - Bài 6: AES-128.
5. Công nghệ sử dụng và các giới hạn thư viện.
6. Yêu cầu môi trường:
   - Phiên bản Python tương thích.
   - Git.
   - pip.
7. Cấu trúc thư mục và mô tả vai trò từng thư mục/file chính.
8. Hướng dẫn tạo môi trường ảo tên `env`.
9. Hướng dẫn kích hoạt môi trường ảo trên Linux/macOS và Windows.
10. Hướng dẫn cài dependencies từ `requirements.txt`.
11. Hướng dẫn chạy chương trình từ thư mục gốc.
12. Hướng dẫn chạy test.
13. Hướng dẫn chạy demo/trace từng bước.
14. Ví dụ lệnh chạy và kết quả kiểm thử quan trọng.
15. Các quy ước đầu vào: bảng ký tự, padding, định dạng khóa và block.
16. Tình trạng triển khai từng bài, chỉ đánh dấu hoàn thành khi đã kiểm thử thực tế.

Ví dụ hướng dẫn môi trường ảo trên Linux:

```bash
python3 -m venv env
source env/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Windows PowerShell:

```powershell
py -m venv env
.\env\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

README không được ghi kết quả test chưa chạy. Cập nhật số lượng test PASS/FAIL và ví dụ output sau khi có kết quả thực tế.

## 10. Git – khởi tạo repository và commit theo từng bài

Bắt buộc quản lý dự án bằng Git.

### 10.1. Khởi tạo

- Trước tiên kiểm tra workspace có phải Git repository hay không bằng `git status`.
- Nếu chưa có repository, chạy `git init`.
- Nếu đã có repository, không chạy `git init` đè lên hoặc làm thay đổi lịch sử hiện tại.
- Tạo `.gitignore` phù hợp cho Python, tối thiểu loại trừ:
  - `env/`, `.venv/`, `venv/`.
  - `__pycache__/`, `*.py[cod]`.
  - `.pytest_cache/`.
  - file log tạm và file môi trường riêng.
- Không đưa môi trường ảo vào Git.
- Không tự ý cấu hình remote hoặc push lên GitHub nếu người dùng chưa yêu cầu.

### 10.2. Commit sau mỗi bài

Sau khi hoàn thành và kiểm thử PASS một bài, phải tạo một commit riêng cho bài đó.

Quy ước commit:

```text
chore: initialize Python project structure
feat: implement cryptographic math foundation (assignment 1)
feat: implement substitution ciphers (assignment 2)
feat: implement transposition ciphers (assignment 3)
feat: implement cryptanalysis techniques (assignment 4)
feat: implement DES encryption and decryption (assignment 5)
feat: implement AES-128 encryption and decryption (assignment 6)
test: add integration tests and verify all modules
docs: complete project README
```

Quy trình cho từng bài:

1. Hoàn thiện code của bài.
2. Chạy test riêng cho bài.
3. Chạy demo thành công và demo lỗi.
4. Kiểm tra lại thay đổi bằng `git diff` và `git status`.
5. Chỉ khi các kiểm thử liên quan PASS mới stage các file thuộc phạm vi bài đó.
6. Commit với message tương ứng.
7. Báo lại commit hash và kết quả test.

Nếu test FAIL:
- Không được commit với nội dung tuyên bố bài đã hoàn thành.
- Phân tích nguyên nhân, sửa lỗi và chạy lại test.
- Không che giấu test FAIL.

Nếu Git chưa có `user.name` hoặc `user.email`, kiểm tra và yêu cầu người dùng cấu hình; không tự ý giả danh hoặc tự đặt danh tính commit.

Các thay đổi dùng chung (ví dụ sửa core để phục vụ bài sau) phải được kiểm tra cẩn thận. Không đưa các file chưa hoàn thành của bài sau vào commit của bài trước nếu có thể tách riêng.

## 11. Quy trình thực hiện

Thực hiện tuần tự, không triển khai ồ ạt:

### Phase 1 – Khảo sát và khởi tạo
- Đọc PDF và trích xuất checklist yêu cầu.
- Kiểm tra workspace, file hiện có và Git status.
- Đề xuất cấu trúc dự án.
- Khởi tạo Git nếu chưa có.
- Tạo `.gitignore`, `requirements.txt`, README khung.
- Tạo môi trường ảo `env` nếu phù hợp với workspace.
- Commit phần khởi tạo.

### Phase 2 – Bài 1
- Triển khai Modular Arithmetic và Matrix Operations.
- Viết unit test.
- Chạy demo trace thành công và lỗi.
- Lưu log kết quả chạy thực tế.
- Cập nhật README.
- Commit riêng Bài 1.

### Phase 3 – Bài 2
- Triển khai toàn bộ Substitution Ciphers.
- Viết unit test và demo trace.
- Bắt buộc có demo khóa hợp lệ và khóa không khả nghịch.
- Lưu log, cập nhật README và commit riêng Bài 2.

### Phase 4 – Bài 3
- Triển khai toàn bộ Transposition Ciphers.
- Test mã hóa/giải mã, trường hợp biên.
- Demo trace từng bước.
- Lưu log, cập nhật README và commit riêng Bài 3.

### Phase 5 – Bài 4
- Triển khai Cryptanalysis.
- Test dữ liệu mẫu, trường hợp không đủ dữ liệu và kết quả ứng viên.
- Demo trace.
- Lưu log, cập nhật README và commit riêng Bài 4.

### Phase 6 – Bài 5
- Triển khai DES.
- Kiểm thử test vector chuẩn.
- Demo trace các vòng.
- Triển khai reduced DES brute-force có giới hạn.
- Lưu log, cập nhật README và commit riêng Bài 5.

### Phase 7 – Bài 6
- Triển khai AES-128.
- Kiểm thử test vector chuẩn.
- Demo trace các vòng.
- Lưu log, cập nhật README và commit riêng Bài 6.

### Phase 8 – Tích hợp và nghiệm thu
- Chạy toàn bộ test suite.
- Chạy thử CLI từ đầu đến cuối.
- Kiểm tra requirements cài được trong môi trường ảo sạch.
- Kiểm tra README và cấu trúc thư mục.
- Kiểm tra Git history có commit riêng cho từng bài.
- Sửa lỗi phát hiện được và commit phần tích hợp cuối cùng.

Sau mỗi phase, báo cáo ngắn gọn:
- File đã tạo/sửa.
- Chức năng đã hoàn thành.
- Lệnh đã chạy.
- Kết quả test thực tế.
- Demo thành công và demo lỗi.
- Commit hash.
- Việc còn tồn tại.

## 12. Điều kiện nghiệm thu cuối cùng

Chỉ tuyên bố hoàn thành khi tất cả điều kiện sau được đáp ứng:

- [ ] Đủ 6 bài theo PDF.
- [ ] Tự cài đặt toàn bộ thuật toán, không dùng thư viện mật mã có sẵn.
- [ ] Code có chú thích ở từng phần logic quan trọng.
- [ ] Có chế độ hiển thị trực quan từng bước thực thi.
- [ ] Trace được sinh từ logic thực tế, không phải log giả.
- [ ] Mỗi bài có test thành công và test lỗi phù hợp.
- [ ] Có trường hợp khóa/ma trận không khả nghịch và chương trình từ chối đúng.
- [ ] DES-64 test vector PASS.
- [ ] AES-128 test vector PASS.
- [ ] Có `requirements.txt` với phiên bản thư viện cụ thể.
- [ ] Có README đầy đủ yêu cầu, cấu trúc thư mục, môi trường ảo `env`, cài đặt và cách chạy.
- [ ] Có `.gitignore`.
- [ ] Đã `git init` nếu workspace ban đầu chưa phải repository.
- [ ] Có commit riêng sau mỗi bài hoàn thành.
- [ ] Toàn bộ test suite PASS.
- [ ] Chạy được chương trình từ hướng dẫn trong README.

## 13. Bắt đầu thực hiện

**Bắt đầu bằng Phase 1: đọc PDF, khảo sát workspace và Git status.**

Trước khi sửa file, hãy trình bày kế hoạch ngắn gọn và các điểm cần xác nhận (nếu có). Sau đó thực hiện từng phase theo đúng quy trình.

Nhắc lại: **chưa viết báo cáo học thuật, chưa tạo báo cáo PDF. Ưu tiên hoàn thiện code, trace trực quan, test thực tế, README, requirements.txt và Git commit theo từng bài.**
