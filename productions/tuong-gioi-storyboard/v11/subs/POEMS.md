# Tưởng Giới v11 — Phụ đề lục bát + hát ru À ơi (90 s, 14 nhịp)

Phụ đề thơ lục bát (mỗi nhịp một cặp 6–8, tối đa 2 dòng trên màn hình, mỗi dòng ≤ 42 ký tự), định giờ theo `beats-v11.json` (b01 0.0 s … b13 83.0–90.0 s). Chữ tiếng Việt do **agy** viết (giữ nguyên ở `agy_raw.json`; prompt ở `agy_prompt.txt`, chạy bằng `run_agy.py`); lane này chỉ kiểm thi luật và dựng `subs.json` + SRT.

## Hát ru của bà (b01 và b13)

- VI: “À ơi, cháu ngủ bình an,” / “Bà ru cổ tích, trăng ngàn chở che.” / “Dù qua trăm suối ngàn non,” / “Vòng tay bà đợi, đứa con trở về.”
- EN: “Lullaby, sleep safe and sound,” / “Grandma sings old tales beneath the moon's shelter.” / “Though you cross a hundred streams and peaks,” / “Grandma's arms wait for her child to come home.”
- Giọng bà: sạch ở b01, trong veo trở lại một mình dưới thẻ thơ ở b13 (vỡ reverbed ở b02, muffled dưới trận chiến, tắt ở mắt Kim Quy b12 — xem `beats-v11.json` → `lullaby.states`).

## 14 cặp lục bát theo nhịp

| Nhịp | Mốc | Tiêu đề | Tiếng Việt (6 / 8) | English |
|---|---|---|---|---|
| `b01` | 0–6s | Lời hứa trong màn | Màn khuya bà kể Mỵ Châu,<br>Bé Linh năm tuổi hẹn câu cứu nàng. | Under the net, five-year-old Linh vows to save My Chau. |
| `b02` | 6–13s | Đêm giỗ vỡ lễ | Mười năm đêm giỗ khói mờ,<br>Đĩa rơi, tràng ngọc kéo bờ hồ đen. | Ten years on, a broken plate—the jade beads pull her to the black lake. |
| `b03` | 13–20s | Tộc Rùa xứ Thanh Giang | Thanh Giang Rùa gửi mai lành,<br>Cứu Kim Quy thoát, mở nhanh đường về. | In Thanh Giang, the Turtle Clan gifts a map-shell: free Kim Quy to go home. |
| `b04` | 20–24s | Thác vàng mã Tam Giới | Cổng Tam Giới mở bốn bề,<br>Thác vàng mã cuốn, trăng kề Phượng bay. | Through the Three-Realms Gate, paper gold sweeps her beneath Phoenix wings. |
| `b05` | 24–29s | Phục kích Mỏ Kim Tiền | Kim Tiền phục kích vây dày,<br>Xích tù quật cướp, mở ngay lối rừng. | Ambushed at Kim Tien Mine, prison chains scatter raiders and open the woods. |
| `b06` | 29–35s | Đèn lồng Chú Cuội | Đèn lồng Cuội đón vui mừng,<br>Bóng Hằng soi lối, sáng bừng Làng Đa. | Cuoi's paper lantern lights the night forest to Lang Da under Chi Hang's moon. |
| `b07` | 35–43s | Thạch Sanh: nhát rìu | Thạch Sanh rìu chém hang ma,<br>Ôm mai Linh nép, lửa tà Chằn Tinh. | Thach Sanh cleaves Chan Tinh's fire; Linh ducks behind him clutching the shell. |
| `b08` | 43–49s | Thạch Sanh: Chằn Tinh gục | Chằn Tinh gục xuống tan tành,<br>Cửa hang sập đổ, mai xanh soi đường. | Chan Tinh falls as the cave collapses; the green shell lights Linh's escape. |
| `b09` | 49–55s | Núi Sơn Tinh | Sơn Tinh dựng núi ngang trời,<br>Mưa xiên sét quất, đất dời khe sâu. | Son Tinh raises mountains across the path as rain and lightning lash the gorge. |
| `b10` | 55–63s | Sóng Thủy Tinh | Thủy Tinh cuộn sóng rồng gào,<br>Che mai Linh vượt, lũ trào mênh mông. | Thuy Tinh's dragon wave crashes down; Linh shields her face with the shell. |
| `b11` | 63–71s | Sơn Tinh – Thủy Tinh đại chiến | Hai thần núi sóng giao tranh,<br>Giơ mai ngọc biếc, tìm nhanh lối mòn. | Between warring gods of peak and flood, Linh raises the jade shell for a way. |
| `b11r` | 71–75s | Linh phản ứng (insert) | Đá bay bọt sóng quất tràn,<br>Mai rùa bùng sáng, ngọc lan che mình. | Stone and spray lash Linh's face; the shell flares jade-green to shield her. |
| `b12` | 75–83s | Mở ấn Cây Đa + Thần Kim Quy thức tỉnh | Cây Đa mai đốt bùa tàn,<br>Thần Kim Quy thức, ngọc lan rễ già. | The shell burns the banyan's seal; Kim Quy's jade eyes awaken over Linh. |
| `b13` | 83–90s | Thẻ thơ + 想界 | Ngọc xanh bừng sáng nước non,<br>Huyền thiêng Tưởng Giới, đứa con trở về. | Jade light illuminates the realm—Tuong Gioi, the child returns home. |

## Thẻ thơ kết (b13)

Thẻ đen `Ngọc xanh bừng sáng nước non, Huyền thiêng Tưởng Giới, đứa con trở về.` dưới đại tự **想界 — Tưởng Giới: Đứa Con Trở Về**; cặp b13 trong bảng trên chính là verse-card text (`subs.json` → `verse_card_text`), xuất hiện trọn 83.0–90.0 s cùng lời ru trong veo.

Thi luật (kiểm bằng `build_subs_v11.py`): số tiếng 6/8 + vần lưng (tiếng 6 câu 6 ↔ tiếng 6 câu 8) + ≤42 ký tự/dòng — đạt 14/14 cặp, hỏng 0. Bảng chi tiết trong `NOTES.md`.
