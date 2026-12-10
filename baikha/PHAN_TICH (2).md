# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | Ba tham số kiểu chuỗi: mã bài, tên bài và tên ca sĩ. Khoảng trắng hai đầu được bỏ; mã bài đổi thành chữ hoa; tên ca sĩ chuẩn hóa bằng `title()`. | Chuỗi `Đã thêm: MÃ - TÊN - CA_SĨ`, đồng thời thêm node cuối và tăng `size`. | Khi danh sách rỗng, bài mới vừa là `head` vừa là `tail`; `tail.next` luôn là `None`. |
| `count_by_artist(artist)` | `artist`: chuỗi tên ca sĩ. Chuẩn hóa bằng `strip()` và `title()`. | Số bài của ca sĩ đó, kiểu `int`. | Không có bài hoặc danh sách rỗng thì trả về `0`. |
| `remove_by_artist(artist)` | `artist`: chuỗi tên ca sĩ. Chuẩn hóa bằng `strip()` và `title()`. | `Đã bỏ k bài của Tên Ca Sĩ.` với `k > 0`. | Không tìm thấy ca sĩ thì `Không có bài nào của Tên Ca Sĩ.`; gỡ ở đầu, cuối, xen kẽ hoặc toàn bộ danh sách đều cập nhật `head`, `tail`, `size`. |
| `to_lines()` | Không có tham số. | `list[str]`, mỗi phần tử có dạng `1. Mã - Tên - Ca sĩ`, theo đúng thứ tự danh sách. | Khi danh sách rỗng trả về `["Danh sách phát đang trống."]`. |

## 2. Giải pháp cho remove_by_artist

- Node cần giữ khi duyệt: giữ `previous` là node cuối đã được giữ và `current` là node đang xét. Nếu node cần giữ, cập nhật `previous = current`; nếu node cần gỡ, không cập nhật `previous`.
- Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao? Có. Lưu `next_node = current.next` trước khi gỡ, sau đó đặt `current = next_node` để tiếp tục duyệt phần còn lại. Dù bỏ nhiều node liền nhau, node sau node vừa gỡ vẫn được xét.
- Cách xử lý các bài ở đầu danh sách: dùng `previous is None` để nhận biết node đầu. Khi gỡ, gán `head = current.next`; nếu node sau là ca sĩ cần gỡ tiếp, tiếp tục có `previous is None`.
- Nơi xác định lại `tail`: sau khi duyệt xong, nếu `size == 0` thì `tail = None`. Nếu còn bài, duyệt từ `head` đến node có `next is None` và gán node đó cho `tail`.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| Ban đầu | `head` | ZM001 - Bình minh trên phố - Hoàng Lan | Gỡ | ZM002 - Mưa đêm - Hoàng Lan -> ZM003 -> ZM004 -> ZM005 -> ZM006 |
| 1 | ZM001.next, tức ZM002 | ZM002 - Mưa đêm - Hoàng Lan | Gỡ | ZM003 - Đường về nhà - Minh Khôi -> ZM004 -> ZM005 -> ZM006 |
| 2 | ZM002.next, tức ZM003 | ZM003 - Đường về nhà - Minh Khôi | Giữ | ZM003 -> ZM004 -> ZM005 -> ZM006 |
| 3 | ZM003.next, tức ZM004 | ZM004 - Phố cũ - Hoàng Lan | Gỡ | ZM003 -> ZM005 -> ZM006 |
| 4 | ZM004.next, tức ZM005 | ZM005 - Gió qua thềm - Thu An | Giữ | ZM003 -> ZM005 -> ZM006 |
| 5 | ZM005.next, tức ZM006 | ZM006 - Ngày nắng - Thu An | Giữ | ZM003 -> ZM005 -> ZM006 |
| Kết thúc | `None` | Không còn | - | `head=ZM003`, `tail=ZM006`, `size=3` |

## 4. Mã giả của remove_by_artist

```text
chuẩn hóa tên ca sĩ cần bỏ
previous = None
current = head
removed = 0

while current khác None:
    if ca sĩ của current bằng tên cần bỏ:
        if previous là None:
            head = current.next
        else:
            previous.next = current.next
        removed = removed + 1
        size = size - 1
        next_node = current.next
        current.next = None
        current = next_node
    else:
        previous = current
        current = current.next

if size == 0:
    head = None
    tail = None
else:
    tail = head
    while tail.next khác None:
        tail = tail.next

if removed == 0:
    trả về thông báo không có bài
trả về thông báo đã bỏ removed bài
```

Giải pháp duyệt một lần, gỡ node ngay trên danh sách và không tạo danh sách liên kết mới.

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(1) | Có `tail`, nên nối node mới vào cuối không cần duyệt. |
| `count_by_artist` | O(n) | Phải duyệt danh sách để kiểm tra từng node. |
| `remove_by_artist` | O(n) | Duyệt một lần qua danh sách; bước xác định lại `tail` cũng có thể mất O(n) khi còn bài, vì vậy tổng vẫn O(n). |
| `to_lines` | O(n) | Duyệt toàn bộ danh sách và tạo đúng một dòng cho mỗi bài. |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn O(n^2) trong trường hợp xấu nhất. Mỗi lần tìm có thể duyệt gần n node và thực hiện thêm nhiều lần, trong khi `remove_by_artist` làm cả việc tìm và gỡ trong một lần duyệt O(n).
