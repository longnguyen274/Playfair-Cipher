class PlayfairCipher:
    def __init__(self, key):
        self.matrix = self._create_matrix(key)
        # Tạo từ điển để tìm vị trí nhanh hơn
        self.pos = {self.matrix[r][c]: (r, c) for r in range(5) for c in range(5)}

    def _create_matrix(self, key):
        key = key.upper().replace("J", "I")
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        combined = ""
        for char in key + alphabet:
            if char.isalpha() and char not in combined:
                combined += char

        # Chia thành ma trận 5x5
        return [list(combined[i:i + 5]) for i in range(0, 25, 5)]

    def _prepare_text(self, text):
        # Chỉ giữ lại chữ cái, đổi J thành I
        text = "".join(c.upper() for c in text if c.isalpha()).replace("J", "I")

        res = []
        i = 0
        while i < len(text):
            res.append(text[i])
            if i + 1 < len(text):
                if text[i] == text[i + 1]:
                    res.append("X")  # Chèn X nếu 2 chữ cái giống nhau đứng cạnh
                else:
                    res.append(text[i + 1])
                    i += 1
            i += 1

        if len(res) % 2 != 0:
            res.append("X")  # Độn X nếu lẻ ký tự
        return "".join(res)

    def encrypt(self, plaintext):
        prepared = self._prepare_text(plaintext)
        ciphertext = ""

        for i in range(0, len(prepared), 2):
            char1, char2 = prepared[i], prepared[i + 1]
            r1, c1 = self.pos[char1]
            r2, c2 = self.pos[char2]

            if r1 == r2:  # Cùng hàng
                ciphertext += self.matrix[r1][(c1 + 1) % 5] + self.matrix[r2][(c2 + 1) % 5]
            elif c1 == c2:  # Cùng cột
                ciphertext += self.matrix[(r1 + 1) % 5][c1] + self.matrix[(r2 + 1) % 5][c2]
            else:  # Hình chữ nhật
                ciphertext += self.matrix[r1][c2] + self.matrix[r2][c1]
        return ciphertext


# --- CHẠY KIỂM THỬ ---
if __name__ == "__main__":
    # Thay 'MONARCHY' bằng key trong buổi học của bạn nếu có key khác
    key_input = "MONARCHY"
    message = "Do you like to study a cryptography course"

    pf = PlayfairCipher(key_input)
    cipher_text = pf.encrypt(message)

    print(f"--- PLAYFAIR CIPHER TEST ---")
    print(f"Key: {key_input}")
    print(f"Plaintext: {message}")
    print(f"Formatted: {pf._prepare_text(message)}")
    print(f"Ciphertext: {cipher_text}")