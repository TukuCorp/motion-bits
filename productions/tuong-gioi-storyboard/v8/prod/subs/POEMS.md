# Tưởng Giới v8 — 3 Phương Án Phụ Đề Thơ (60 s)

Ba phương án chuyển toàn bộ phụ đề văn xuôi của bản dựng 60 giây sang thể thơ tiếng Việt để teaser ngân vang như một thiên sử ca / cổ tích được hát kể. Tất cả bám sát cốt truyện `beats-v8.json`, mốc thời gian `shots-v8.json`, giữ **tối đa 2 dòng trên màn hình cùng lúc** (kiểu chữ `Noto Sans Bold 62 px` + dải mờ đáy khung giống `v8_subs.ass`) để đọc rõ trên điện thoại 390 px.

## Tóm tắt 3 phương án & Lý do chọn thể C

| Phương án | Thể thơ | Nhịp hiển thị trên màn hình | Sắc thái & ưu điểm |
|---|---|---|---|
| **A** (`subs-A-lucbat.ass`) | **Lục bát liên hoàn** (6–8) | 1 cặp 2 dòng/cảnh (`b09` chia 2 cặp cho `s09a` và `s09b`; 11 cặp = 22 câu nối vần xuyên suốt) | Chậm rãi, dễ đọc nhất (14 chữ/nhịp), ngân vang đúng chất truyện thơ Nôm – ca dao cổ tích Việt. |
| **B** (`subs-B-songthat.ass`) | **Song thất lục bát liên vận** (7–7–6–8) | 10 khổ 4 câu, chia 2+2 dòng/nhịp (`b09`: `s09a` mang 7–7, `s09b` mang 6–8) | Bi tráng, giàu chất *ngâm khúc* (*Chinh phụ ngâm*), gói trọn cả chi tiết phụ (Lý Thông rình sau đá, Thục Vương, bánh xe gỗ). |
| **C** (`subs-C-ngungon.ass`) | **Ngũ ngôn kể tích** (5–5–5–5, hát dặm / thơ năm chữ) | 10 khổ 4 câu, chia 2+2 dòng/nhịp (`b09`: `s09a` câu 1–2, `s09b` câu 3–4) | **Lý do chọn:** dòng 5 chữ (~18–24 ký tự) là độ dài **sạch và dễ quét nhất trên màn hình điện thoại 390 px**, gõ nhịp như tiếng trống đồng – phách kể chuyện ở các cảnh hành động nhanh 4–5 giây (`b04–b08`) mà vẫn lắng sâu ở cảnh lời hứa (`b01`) và giọt lệ nhớ bà (`b09b`). |

> **Ghi chú cảnh kết `b10` (`s10`, 53–60 s):** Cả 3 phương án đều có khổ/cặp kết cho nhịp `b10` khớp với lúc đại tự **想界 — Tưởng Giới – Đứa Con Trở Về** hiện lên (mỗi khổ/cặp đứng trọn vẹn và nối vần từ `b09b`). Nếu bản dựng cuối muốn để `s10` hoàn toàn sạch chữ phụ đề, chỉ cần bỏ 1–2 dòng `Dialogue` cuối trong file `.ass` mà không ảnh hưởng nhịp trước.

## So sánh song song 3 phương án theo 10 nhịp

| Nhịp | Mốc | A — Lục bát (6–8) | B — Song thất lục bát (7–7–6–8) | C — Ngũ ngôn kể tích (5–5–5–5) |
|---|---|---|---|---|
| **b01** Lời hứa trong màn | 0–6s (`s01`) | Màn khuya bà kể Mỵ Châu,<br>Bé Linh năm tuổi hẹn câu cứu nàng. | Nghe bà kể chuyện xưa đêm tối,<br>Bóng trên màn gợi nỗi Mỵ Châu.<br>Bé Linh năm tuổi gật đầu,<br>Vào miền cổ tích hẹn câu cứu nàng. | Trong màn nghe bà kể,<br>Chuyện công chúa Mỵ Châu.<br>Bé Linh tròn năm tuổi,<br>Thề cứu nàng, nguyện cầu. |
| **b02** Đêm giỗ vỡ lễ | 6–13s (`s02`) | Mười năm đêm giỗ khói nhang,<br>Đĩa rơi vỡ lễ, ôm tràng ngọc xanh. | Mười năm giỗ, trước nhang đĩa vỡ,<br>Chuỗi ngọc bà rực rỡ ánh xanh.<br>Ôm tràng ngọc chạy thật nhanh,<br>Hướng ra bến nước, đêm thanh mặt hồ. | Mười năm, đĩa lễ vỡ,<br>Chuỗi ngọc bừng ánh xanh.<br>Rời bàn thờ khói phủ,<br>Linh ra hồ thật nhanh. |
| **b03** Tộc Rùa xứ Thanh Giang | 13–20s (`s03`) | Thanh Giang Rùa gửi mai lành,<br>Cứu Kim Quy thoát, mở nhanh đường về. | Rơi đáy nước, sóng xô lạc bến,<br>Dòng Thanh Giang dẫn đến Rùa trời.<br>Cụ trao mai cổ dặn lời,<br>Cứu Kim Quy thoát, về nơi quê nhà. | Rơi hồ vào sương bạc,<br>Lạc Thanh Giang mù xa.<br>Tộc Rùa trao mai cổ:<br>Cứu Kim Quy, về nhà! |
| **b04** Thác vàng mã Tam Giới | 20–24s (`s04`) | Cổng Tam Giới mở bốn bề,<br>Thác vàng mã cuốn, trăng kề Phượng bay. | Theo mai cổ, bước ra ngưỡng mới,<br>Vào không trung Tam Giới gió gào.<br>Thác vàng mã cuốn rơi nhào,<br>Phượng Hoàng sải cánh trăng cao dặm trường. | Đeo mai qua Tam Giới,<br>Thác vàng mã cuốn nhào.<br>Giữa xoáy trời cuồn cuộn,<br>Cánh Phượng Hoàng trăng cao. |
| **b05** Phục kích Mỏ Kim Tiền | 24–29s (`s05`) | Kim Tiền phục kích vây dày,<br>Xích tù quật cướp, mở ngay lối rừng. | Núi tiền chất, Thục Vương vây phục,<br>Mỏ Kim Tiền xe ngục vang rền.<br>Nép sau bánh gỗ kề bên,<br>Xích tù quật cướp, chạy lên phía rừng. | Mỏ Kim Tiền phục kích,<br>Xích cũi tù quật tan.<br>Băng cướp lùi tán loạn,<br>Linh thoát vào rừng ngàn. |
| **b06** Đèn lồng Chú Cuội | 29–35s (`s06`) | Đèn lồng Cuội đón vui mừng,<br>Bóng Hằng soi lối, sáng bừng Làng Đa. | Rừng đa vắng, ánh bừng sao tỏ,<br>Chú Cuội nâng đèn nhỏ dưới trăng.<br>Bóng tiên thấp thoáng Chị Hằng,<br>Làng Đa dẫn lối, sương giăng cuối đèo. | Giữa rừng đa đêm tối,<br>Cuội giơ đèn dưới trăng.<br>Về Làng Đa chỉ lối,<br>Ngời bóng tiên Chị Hằng. |
| **b07** Ải hang Chằn Tinh | 35–40s (`s07`) | Chằn Tinh chặn lối hang ma,<br>Thạch Sanh rìu chém, Linh ra giữa trời. | Ải hang hiểm, nhũ treo lối chắn,<br>Chàng Thạch Sanh chém rắn Chằn Tinh.<br>Lý Thông sau cột lặng rình,<br>Luồn ven vách đá, bóng Linh thoát vòng. | Cửa hang sâu hiểm trở,<br>Thạch Sanh đánh Chằn Tinh.<br>Lý Thông rình sau đá,<br>Ôm mai, Linh lách mình. |
| **b08** Sơn – Thủy chia cõi | 40–45s (`s08`) | Sơn Tinh dựng núi cao vời,<br>Thủy Tinh cuộn sóng biển khơi dâng tràn. | Cõi Tưởng Giới rung lòng đất rạn,<br>Núi Sơn Tinh dựng vạn tầng mây.<br>Thủy Tinh sóng dữ dâng đầy,<br>Linh lao đá nứt, hướng cây Đa già. | Sơn Tinh nâng vách núi,<br>Thủy Tinh sóng gầm rền.<br>Cõi chia, đường đá nứt,<br>Linh giơ mai tiến lên. |
| **b09** Mở ấn Cây Đa Lớn | 45–53s (`s09a`+`s09b`) | Cây Đa mai đốt bùa tàn,<br>Thần Kim Quy thức, ánh lan khói mờ.<br>Lệ rơi soi bóng bà chờ,<br>Liệu con có kịp giấc mơ vẹn tròn? | Dâng mai đốt Cây Đa bùa khóa,<br>Thần Kim Quy thức lóa ánh ngời.<br>Bóng bà trong lệ khẽ rơi,<br>Liệu con có kịp vượt khơi trở về? | Gốc Đa, mai đốt ấn,<br>Mắt Kim Quy sáng ngời.<br>Lệ soi bóng bà vẫy:<br>“Kịp về không, con ơi?” |
| **b10** Áp-phích 想界 | 53–60s (`s10`) | Ngọc xanh bừng sáng nước non,<br>Huyền thiêng Tưởng Giới, đứa con trở về. | Ánh ngọc tỏa sơn khê mực nước,<br>Ngàn huyền linh xoay trước núi non.<br>Giữa tâm, Linh đứng vẹn tròn,<br>Bừng lên Tưởng Giới, đứa con trở về. | Ngọc xanh bừng mực nước,<br>Huyền thoại tụ bốn bề.<br>Mở bức tranh Tưởng Giới,<br>Gọi đứa con trở về. |

## Bảng kiểm thi luật — Phương án A: Lục bát (6–8 liên hoàn)

Luật kiểm: `Câu 6` = 6 tiếng (`2=B, 4=T, 6=B`); `Câu 8` = 8 tiếng (`2=B, 4=T, 6=B, 8=B`, `tiếng 6 ≠ ngang/huyền tiếng 8`); vần lưng `L6 ↔ B6` (vần chính); vần chân liên hoàn `B8(n) ↔ L6(n+1)` (vần chính).

| Cảnh | Dòng | Câu thơ | Tiếng | Bằng–Trắc (2–4–6–8) | Vần & Thanh điệu | Đạt |
|---|---|---|---:|---|---|---|
| `s01` | 6 | Màn khuya bà kể Mỵ Châu, | 6 | `B-T-B` | mở vần L6 **Châu** (`-âu`, ngang) | OK |
| `s01` | 8 | Bé Linh năm tuổi hẹn câu cứu nàng. | 8 | `B-T-B-B` | B6 **câu** (`-âu`, ngang) · B8 **nàng** (`-ang`, huyền) | OK |
| `s02` | 6 | Mười năm đêm giỗ khói nhang, | 6 | `B-T-B` | nối `nàng` → L6 **nhang** (`-ang`, ngang) | OK |
| `s02` | 8 | Đĩa rơi vỡ lễ, ôm tràng ngọc xanh. | 8 | `B-T-B-B` | B6 **tràng** (`-ang`, huyền) · B8 **xanh** (`-anh`, ngang) | OK |
| `s03` | 6 | Thanh Giang Rùa gửi mai lành, | 6 | `B-T-B` | nối `xanh` → L6 **lành** (`-anh`, huyền) | OK |
| `s03` | 8 | Cứu Kim Quy thoát, mở nhanh đường về. | 8 | `B-T-B-B` | B6 **nhanh** (`-anh`, ngang) · B8 **về** (`-ê`, huyền) | OK |
| `s04` | 6 | Cổng Tam Giới mở bốn bề, | 6 | `B-T-B` | nối `về` → L6 **bề** (`-ê`, huyền) | OK |
| `s04` | 8 | Thác vàng mã cuốn, trăng kề Phượng bay. | 8 | `B-T-B-B` | B6 **kề** (`-ê`, huyền) · B8 **bay** (`-ay`, ngang) | OK |
| `s05` | 6 | Kim Tiền phục kích vây dày, | 6 | `B-T-B` | nối `bay` → L6 **dày** (`-ay`, huyền) | OK |
| `s05` | 8 | Xích tù quật cướp, mở ngay lối rừng. | 8 | `B-T-B-B` | B6 **ngay** (`-ay`, ngang) · B8 **rừng** (`-ưng`, huyền) | OK |
| `s06` | 6 | Đèn lồng Cuội đón vui mừng, | 6 | `B-T-B` | nối `rừng` → L6 **mừng** (`-ưng`, huyền) | OK |
| `s06` | 8 | Bóng Hằng soi lối, sáng bừng Làng Đa. | 8 | `B-T-B-B` | B6 **bừng** (`-ưng`, huyền) · B8 **Đa** (`-a`, ngang) | OK |
| `s07` | 6 | Chằn Tinh chặn lối hang ma, | 6 | `B-T-B` | nối `Đa` → L6 **ma** (`-a`, ngang) | OK |
| `s07` | 8 | Thạch Sanh rìu chém, Linh ra giữa trời. | 8 | `B-T-B-B` | B6 **ra** (`-a`, ngang) · B8 **trời** (`-ơi`, huyền) | OK |
| `s08` | 6 | Sơn Tinh dựng núi cao vời, | 6 | `B-T-B` | nối `trời` → L6 **vời** (`-ơi`, huyền) | OK |
| `s08` | 8 | Thủy Tinh cuộn sóng biển khơi dâng tràn. | 8 | `B-T-B-B` | B6 **khơi** (`-ơi`, ngang) · B8 **tràn** (`-an`, huyền) | OK |
| `s09a` | 6 | Cây Đa mai đốt bùa tàn, | 6 | `B-T-B` | nối `tràn` → L6 **tàn** (`-an`, huyền) | OK |
| `s09a` | 8 | Thần Kim Quy thức, ánh lan khói mờ. | 8 | `B-T-B-B` | B6 **lan** (`-an`, ngang) · B8 **mờ** (`-ơ`, huyền) | OK |
| `s09b` | 6 | Lệ rơi soi bóng bà chờ, | 6 | `B-T-B` | nối `mờ` → L6 **chờ** (`-ơ`, huyền) | OK |
| `s09b` | 8 | Liệu con có kịp giấc mơ vẹn tròn? | 8 | `B-T-B-B` | B6 **mơ** (`-ơ`, ngang) · B8 **tròn** (`-on`, huyền) | OK |
| `s10` | 6 | Ngọc xanh bừng sáng nước non, | 6 | `B-T-B` | nối `tròn` → L6 **non** (`-on`, ngang) | OK |
| `s10` | 8 | Huyền thiêng Tưởng Giới, đứa con trở về. | 8 | `B-T-B-B` | B6 **con** (`-on`, ngang) · B8 **về** (`-ê`, huyền) | OK |

## Bảng kiểm thi luật — Phương án B: Song thất lục bát (7–7–6–8 liên vận)

Luật kiểm mỗi khổ: `T1` (7 tiếng: `3=T, 5=B, 7=T`, tiếng 5 nối vần Bằng với `B8` khổ trước); `T2` (7 tiếng: `3=B, 5=T` vần trắc với `T1_7`, `7=B`); `L` (6 tiếng: `2=B, 4=T, 6=B` vần bằng với `T2_7`); `B` (8 tiếng: `2=B, 4=T, 6=B` vần bằng với `L6`, `8=B` khác thanh ngang/huyền với `B6`).

| Nhịp | Dòng | Câu thơ | Tiếng | Điểm kiểm Bằng–Trắc | Vần (Trắc / Bằng / Liên vận) | Đạt |
|---|---|---|---:|---|---|---|
| `b01` | 7a | Nghe bà kể chuyện xưa đêm tối, | 7 | `3=T, 5=B, 7=T` | T1_7 **tối** (`-ôi`, T) | OK |
| `b01` | 7b | Bóng trên màn gợi nỗi Mỵ Châu. | 7 | `3=B, 5=T, 7=B` | T2_5 **nỗi** (`-ôi`, T) · T2_7 **Châu** (`-âu`, B) | OK |
| `b01` | 6 | Bé Linh năm tuổi gật đầu, | 6 | `2=B, 4=T, 6=B` | L6 **đầu** (`-âu`, huyền) | OK |
| `b01` | 8 | Vào miền cổ tích hẹn câu cứu nàng. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **câu** (`-âu`, ngang) · B8 **nàng** (`-ang`, huyền) | OK |
| `b02` | 7a | Mười năm giỗ, trước nhang đĩa vỡ, | 7 | `3=T, 5=B, 7=T` | nối `nàng` → T1_5 **nhang** (`-ang`), T1_7 **vỡ** (`-ơ`, T) | OK |
| `b02` | 7b | Chuỗi ngọc bà rực rỡ ánh xanh. | 7 | `3=B, 5=T, 7=B` | T2_5 **rỡ** (`-ơ`, T) · T2_7 **xanh** (`-anh`, B) | OK |
| `b02` | 6 | Ôm tràng ngọc chạy thật nhanh, | 6 | `2=B, 4=T, 6=B` | L6 **nhanh** (`-anh`, ngang) | OK |
| `b02` | 8 | Hướng ra bến nước, đêm thanh mặt hồ. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **thanh** (`-anh`, ngang) · B8 **hồ** (`-ô`, huyền) | OK |
| `b03` | 7a | Rơi đáy nước, sóng xô lạc bến, | 7 | `3=T, 5=B, 7=T` | nối `hồ` → T1_5 **xô** (`-ô`), T1_7 **bến** (`-ên`, T) | OK |
| `b03` | 7b | Dòng Thanh Giang dẫn đến Rùa trời. | 7 | `3=B, 5=T, 7=B` | T2_5 **đến** (`-ên`, T) · T2_7 **trời** (`-ơi`, B) | OK |
| `b03` | 6 | Cụ trao mai cổ dặn lời, | 6 | `2=B, 4=T, 6=B` | L6 **lời** (`-ơi`, huyền) | OK |
| `b03` | 8 | Cứu Kim Quy thoát, về nơi quê nhà. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **nơi** (`-ơi`, ngang) · B8 **nhà** (`-a`, huyền) | OK |
| `b04` | 7a | Theo mai cổ, bước ra ngưỡng mới, | 7 | `3=T, 5=B, 7=T` | nối `nhà` → T1_5 **ra** (`-a`), T1_7 **mới** (`-ơi`, T) | OK |
| `b04` | 7b | Vào không trung Tam Giới gió gào. | 7 | `3=B, 5=T, 7=B` | T2_5 **Giới** (`-ơi`, T) · T2_7 **gào** (`-ao`, B) | OK |
| `b04` | 6 | Thác vàng mã cuốn rơi nhào, | 6 | `2=B, 4=T, 6=B` | L6 **nhào** (`-ao`, huyền) | OK |
| `b04` | 8 | Phượng Hoàng sải cánh trăng cao dặm trường. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **cao** (`-ao`, ngang) · B8 **trường** (`-ương`, huyền) | OK |
| `b05` | 7a | Núi tiền chất, Thục Vương vây phục, | 7 | `3=T, 5=B, 7=T` | nối `trường` → T1_5 **Vương** (`-ương`), T1_7 **phục** (`-uc`, T) | OK |
| `b05` | 7b | Mỏ Kim Tiền xe ngục vang rền. | 7 | `3=B, 5=T, 7=B` | T2_5 **ngục** (`-uc`, T) · T2_7 **rền** (`-ên`, B) | OK |
| `b05` | 6 | Nép sau bánh gỗ kề bên, | 6 | `2=B, 4=T, 6=B` | L6 **bên** (`-ên`, ngang) | OK |
| `b05` | 8 | Xích tù quật cướp, chạy lên phía rừng. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **lên** (`-ên`, ngang) · B8 **rừng** (`-ưng`, huyền) | OK |
| `b06` | 7a | Rừng đa vắng, ánh bừng sao tỏ, | 7 | `3=T, 5=B, 7=T` | nối `rừng` → T1_5 **bừng** (`-ưng`), T1_7 **tỏ** (`-o`, T) | OK |
| `b06` | 7b | Chú Cuội nâng đèn nhỏ dưới trăng. | 7 | `3=B, 5=T, 7=B` | T2_5 **nhỏ** (`-o`, T) · T2_7 **trăng** (`-ăng`, B) | OK |
| `b06` | 6 | Bóng tiên thấp thoáng Chị Hằng, | 6 | `2=B, 4=T, 6=B` | L6 **Hằng** (`-ăng`, huyền) | OK |
| `b06` | 8 | Làng Đa dẫn lối, sương giăng cuối đèo. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **giăng** (`-ăng`, ngang) · B8 **đèo** (`-eo`, huyền) | OK |
| `b07` | 7a | Ải hang hiểm, nhũ treo lối chắn, | 7 | `3=T, 5=B, 7=T` | nối `đèo` → T1_5 **treo** (`-eo`), T1_7 **chắn** (`-ăn`, T) | OK |
| `b07` | 7b | Chàng Thạch Sanh chém rắn Chằn Tinh. | 7 | `3=B, 5=T, 7=B` | T2_5 **rắn** (`-ăn`, T) · T2_7 **Tinh** (`-inh`, B) | OK |
| `b07` | 6 | Lý Thông sau cột lặng rình, | 6 | `2=B, 4=T, 6=B` | L6 **rình** (`-inh`, huyền) | OK |
| `b07` | 8 | Luồn ven vách đá, bóng Linh thoát vòng. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **Linh** (`-inh`, ngang) · B8 **vòng** (`-ong`, huyền) | OK |
| `b08` | 7a | Cõi Tưởng Giới rung lòng đất rạn, | 7 | `3=T, 5=B, 7=T` | nối `vòng` → T1_5 **lòng** (`-ong`), T1_7 **rạn** (`-an`, T) | OK |
| `b08` | 7b | Núi Sơn Tinh dựng vạn tầng mây. | 7 | `3=B, 5=T, 7=B` | T2_5 **vạn** (`-an`, T) · T2_7 **mây** (`-ây`, B) | OK |
| `b08` | 6 | Thủy Tinh sóng dữ dâng đầy, | 6 | `2=B, 4=T, 6=B` | L6 **đầy** (`-ây`, huyền) | OK |
| `b08` | 8 | Linh lao đá nứt, hướng cây Đa già. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **cây** (`-ây`, ngang) · B8 **già** (`-a`, huyền) | OK |
| `b09` | 7a | Dâng mai đốt Cây Đa bùa khóa, | 7 | `3=T, 5=B, 7=T` | nối `già` → T1_5 **Đa** (`-a`), T1_7 **khóa** (`-oa`, T) | OK |
| `b09` | 7b | Thần Kim Quy thức lóa ánh ngời. | 7 | `3=B, 5=T, 7=B` | T2_5 **lóa** (`-oa`, T) · T2_7 **ngời** (`-ơi`, B) | OK |
| `b09` | 6 | Bóng bà trong lệ khẽ rơi, | 6 | `2=B, 4=T, 6=B` | L6 **rơi** (`-ơi`, ngang) | OK |
| `b09` | 8 | Liệu con có kịp vượt khơi trở về? | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **khơi** (`-ơi`, ngang) · B8 **về** (`-ê`, huyền) | OK |
| `b10` | 7a | Ánh ngọc tỏa sơn khê mực nước, | 7 | `3=T, 5=B, 7=T` | nối `về` → T1_5 **khê** (`-ê`), T1_7 **nước** (`-ươc`, T) | OK |
| `b10` | 7b | Ngàn huyền linh xoay trước núi non. | 7 | `3=B, 5=T, 7=B` | T2_5 **trước** (`-ươc`, T) · T2_7 **non** (`-on`, B) | OK |
| `b10` | 6 | Giữa tâm, Linh đứng vẹn tròn, | 6 | `2=B, 4=T, 6=B` | L6 **tròn** (`-on`, huyền) | OK |
| `b10` | 8 | Bừng lên Tưởng Giới, đứa con trở về. | 8 | `2=B, 4=T, 6=B, 8=B` | B6 **con** (`-on`, ngang) · B8 **về** (`-ê`, huyền) | OK |

## Bảng kiểm thi luật — Phương án C: Ngũ ngôn kể tích (5–5–5–5)

Luật kiểm mỗi khổ: 4 câu × 5 tiếng, kết câu luân phiên `T – B(vần) – T – B(vần)` với vần chân chính xác `câu 2 ↔ câu 4`.

| Nhịp | Dòng | Câu thơ | Tiếng | Ký tự | Tiếng cuối (B/T & Vần) | Đạt |
|---|---|---|---:|---:|---|---|
| `b01` | 1 | Trong màn nghe bà kể, | 5 | 21 | kể (hỏi, T) | OK |
| `b01` | 2 | Chuyện công chúa Mỵ Châu. | 5 | 25 | **Châu** (`-âu`, ngang, B) | OK |
| `b01` | 3 | Bé Linh tròn năm tuổi, | 5 | 22 | tuổi (hỏi, T) | OK |
| `b01` | 4 | Thề cứu nàng, nguyện cầu. | 5 | 25 | **cầu** (`-âu`, huyền, B) | OK |
| `b02` | 1 | Mười năm, đĩa lễ vỡ, | 5 | 20 | vỡ (ngã, T) | OK |
| `b02` | 2 | Chuỗi ngọc bừng ánh xanh. | 5 | 25 | **xanh** (`-anh`, ngang, B) | OK |
| `b02` | 3 | Rời bàn thờ khói phủ, | 5 | 21 | phủ (hỏi, T) | OK |
| `b02` | 4 | Linh ra hồ thật nhanh. | 5 | 22 | **nhanh** (`-anh`, ngang, B) | OK |
| `b03` | 1 | Rơi hồ vào sương bạc, | 5 | 21 | bạc (nặng, T) | OK |
| `b03` | 2 | Lạc Thanh Giang mù xa. | 5 | 22 | **xa** (`-a`, ngang, B) | OK |
| `b03` | 3 | Tộc Rùa trao mai cổ: | 5 | 20 | cổ (hỏi, T) | OK |
| `b03` | 4 | Cứu Kim Quy, về nhà! | 5 | 20 | **nhà** (`-a`, huyền, B) | OK |
| `b04` | 1 | Đeo mai qua Tam Giới, | 5 | 21 | Giới (sắc, T) | OK |
| `b04` | 2 | Thác vàng mã cuốn nhào. | 5 | 23 | **nhào** (`-ao`, huyền, B) | OK |
| `b04` | 3 | Giữa xoáy trời cuồn cuộn, | 5 | 25 | cuộn (nặng, T) | OK |
| `b04` | 4 | Cánh Phượng Hoàng trăng cao. | 5 | 28 | **cao** (`-ao`, ngang, B) | OK |
| `b05` | 1 | Mỏ Kim Tiền phục kích, | 5 | 22 | kích (sắc, T) | OK |
| `b05` | 2 | Xích cũi tù quật tan. | 5 | 21 | **tan** (`-an`, ngang, B) | OK |
| `b05` | 3 | Băng cướp lùi tán loạn, | 5 | 23 | loạn (nặng, T) | OK |
| `b05` | 4 | Linh thoát vào rừng ngàn. | 5 | 25 | **ngàn** (`-an`, huyền, B) | OK |
| `b06` | 1 | Giữa rừng đa đêm tối, | 5 | 21 | tối (sắc, T) | OK |
| `b06` | 2 | Cuội giơ đèn dưới trăng. | 5 | 24 | **trăng** (`-ăng`, ngang, B) | OK |
| `b06` | 3 | Về Làng Đa chỉ lối, | 5 | 19 | lối (sắc, T) | OK |
| `b06` | 4 | Ngời bóng tiên Chị Hằng. | 5 | 24 | **Hằng** (`-ăng`, huyền, B) | OK |
| `b07` | 1 | Cửa hang sâu hiểm trở, | 5 | 22 | trở (hỏi, T) | OK |
| `b07` | 2 | Thạch Sanh đánh Chằn Tinh. | 5 | 26 | **Tinh** (`-inh`, ngang, B) | OK |
| `b07` | 3 | Lý Thông rình sau đá, | 5 | 21 | đá (sắc, T) | OK |
| `b07` | 4 | Ôm mai, Linh lách mình. | 5 | 23 | **mình** (`-inh`, huyền, B) | OK |
| `b08` | 1 | Sơn Tinh nâng vách núi, | 5 | 23 | núi (sắc, T) | OK |
| `b08` | 2 | Thủy Tinh sóng gầm rền. | 5 | 23 | **rền** (`-ên`, huyền, B) | OK |
| `b08` | 3 | Cõi chia, đường đá nứt, | 5 | 23 | nứt (sắc, T) | OK |
| `b08` | 4 | Linh giơ mai tiến lên. | 5 | 22 | **lên** (`-ên`, ngang, B) | OK |
| `b09` | 1 | Gốc Đa, mai đốt ấn, | 5 | 19 | ấn (sắc, T) | OK |
| `b09` | 2 | Mắt Kim Quy sáng ngời. | 5 | 22 | **ngời** (`-ơi`, huyền, B) | OK |
| `b09` | 3 | Lệ soi bóng bà vẫy: | 5 | 19 | vẫy (ngã, T) | OK |
| `b09` | 4 | “Kịp về không, con ơi?” | 5 | 23 | **ơi** (`-ơi`, ngang, B) | OK |
| `b10` | 1 | Ngọc xanh bừng mực nước, | 5 | 24 | nước (sắc, T) | OK |
| `b10` | 2 | Huyền thoại tụ bốn bề. | 5 | 22 | **bề** (`-ê`, huyền, B) | OK |
| `b10` | 3 | Mở bức tranh Tưởng Giới, | 5 | 24 | Giới (sắc, T) | OK |
| `b10` | 4 | Gọi đứa con trở về. | 5 | 19 | **về** (`-ê`, huyền, B) | OK |

## Tệp bàn giao

- Bản dựng gốc sạch không phụ đề: `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-nosubs.mp4`
- Tệp phụ đề ASS: `subs-A-lucbat.ass`, `subs-B-songthat.ass`, `subs-C-ngungon.ass`
- Video xem thử (câm, sẵn khe âm thanh 48 kHz): `preview-A.mp4`, `preview-B.mp4`, `preview-C.mp4`
- Dải khung hình kiểm tra (1 khung / 3 giây = 20 khung): `strip-A.png`, `strip-B.png`, `strip-C.png`
