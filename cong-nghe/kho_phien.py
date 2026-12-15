"""Bài B · Kho che dữ liệu theo phiên, mở lại được (T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import sys

import re
from itertools import count

from quet_pii import vi_tri_pii

THE = re.compile(r"<[A-Z_]+_[0-9]+>")


class KhoPhien:
    def __init__(self) -> None:
        self._phien = {}
        # Không tái cấp số thẻ giữa hai phiên, kể cả khi mở lại cùng mã phiên.
        self._so = count(1)

    def che(self, phien: str, van_ban: str) -> str:
        """Che theo vị trí gốc, gộp vùng chồng lấn như mã khách trong email."""
        xuoi, nguoc = self._phien.setdefault(phien, ({}, {}))
        vung = []
        for dau, cuoi, loai, _ in sorted(vi_tri_pii(van_ban)):
            if vung and dau < vung[-1][1]:
                if cuoi > vung[-1][1]:
                    vung[-1] = (vung[-1][0], cuoi, loai)
            else:
                vung.append((dau, cuoi, loai))
        ra = []
        moc = 0
        for dau, cuoi, loai in vung:
            gt = van_ban[dau:cuoi]
            if gt not in xuoi:
                the = f"<{loai}_{next(self._so)}>"
                while the in van_ban:
                    the = f"<{loai}_{next(self._so)}>"
                xuoi[gt] = the
                nguoc[the] = gt
            ra.extend((van_ban[moc:dau], xuoi[gt]))
            moc = cuoi
        return "".join(ra) + van_ban[moc:]

    def mo(self, phien: str, van_ban: str) -> str:
        """Chỉ mở thẻ đã cấp cho phiên hiện tại."""
        if phien not in self._phien:
            return van_ban
        nguoc = self._phien[phien][1]
        return THE.sub(lambda m: nguoc.get(m[0], m[0]), van_ban)

    def dong(self, phien: str) -> None:
        """Xóa cả hai ánh xạ khi khách đăng xuất hoặc hết phiên."""
        self._phien.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
