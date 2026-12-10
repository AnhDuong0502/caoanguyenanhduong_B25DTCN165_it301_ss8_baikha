"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    @staticmethod
    def _normalize_artist(artist):
        return artist.strip().title()

    @staticmethod
    def _artist_of(value):
        parts = value.split(" - ", 2)
        if len(parts) < 3:
            return ""
        return parts[2].strip().title()

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        normalized_artist = self._normalize_artist(artist)
        value = f"{code} - {title} - {normalized_artist}"
        new_node = Node(value)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return f"Đã thêm: {value}"

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        normalized_artist = self._normalize_artist(artist)
        count = 0
        current = self.head
        while current is not None:
            if self._artist_of(current.value) == normalized_artist:
                count += 1
            current = current.next
        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        normalized_artist = self._normalize_artist(artist)
        previous = None
        current = self.head
        removed = 0

        while current is not None:
            if self._artist_of(current.value) == normalized_artist:
                if previous is None:
                    # Gỡ node ở đầu: head phải trỏ sang node kế tiếp.
                    self.head = current.next
                else:
                    # Gỡ node ở giữa hoặc cuối bằng cách nối quanh node bị bỏ.
                    previous.next = current.next

                removed += 1
                self.size -= 1
                next_node = current.next
                current.next = None
                current = next_node
            else:
                previous = current
                current = current.next

        # Xác định lại tail; danh sách rỗng thì cả head và tail đều là None.
        if self.size == 0:
            self.head = None
            self.tail = None
        else:
            self.tail = self.head
            while self.tail.next is not None:
                self.tail = self.tail.next

        if removed == 0:
            return f"Không có bài nào của {normalized_artist}."
        return f"Đã bỏ {removed} bài của {normalized_artist}."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        number = 1
        current = self.head
        while current is not None:
            lines.append(f"{number}. {current.value}")
            number += 1
            current = current.next
        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
