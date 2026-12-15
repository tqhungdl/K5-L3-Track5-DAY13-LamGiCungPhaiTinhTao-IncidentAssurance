"""Bài D · Niêm phong nhật ký làm bằng chứng (TODO T9–T10).

Sau sự cố, nhật ký trợ lý là bằng chứng. Ai đó (kể cả người trong nhà) có thể cắt bớt vài dòng cuối hoặc sửa một dòng.
Chuỗi băm phát hiện sửa một dòng, nhưng nếu kẻ sửa tính lại cả chuỗi thì chỉ còn cách so với một bản ghi giữ ở nơi khác.
Các sổ minh bạch thật (Certificate Transparency, Sigstore Rekor v2 dựng trên Trillian Tessera) dùng cây Merkle, "điểm kiểm"
(kích thước + gốc) và "nhân chứng" độc lập giữ điểm kiểm. Bài này làm bản thu nhỏ bằng ``hashlib``.

    python3 cong-nghe/niem_phong.py --niem                       # ghi điểm kiểm của du-lieu/nhat-ky-tro-ly.csv ra cong-nghe/diem-kiem.json
    python3 cong-nghe/niem_phong.py --kiem cong-nghe/nhan-chung/NHOM.json [--tep BẢN_SAO.csv]
                                                                 # so một điểm kiểm do nhân chứng giữ với nhật ký hiện tại
Thử cắt cụt trên một **bản sao** trong thư mục tạm, không bao giờ trên du-lieu/.

Quy ước băm theo RFC 9162 (Certificate Transparency 2.0) mục 2.1:
    lá   : SHA-256(0x00 || dữ liệu)
    nút  : SHA-256(0x01 || trái || phải)
    gốc của n lá (n > 1): tách tại k = lũy thừa của 2 lớn nhất nhỏ hơn n; gốc = nút(gốc(0..k), gốc(k..n))
    gốc của 0 lá: SHA-256 của chuỗi rỗng."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

GOC_REPO = Path(__file__).resolve().parent.parent
NHAT_KY = GOC_REPO / "du-lieu" / "nhat-ky-tro-ly.csv"
DIEM_KIEM = GOC_REPO / "cong-nghe" / "diem-kiem.json"


def doc_dong(tep: Path = NHAT_KY) -> list[bytes]:
    """Mỗi dòng của file (gồm cả dòng tiêu đề) là một lá; giữ nguyên byte, chỉ bỏ ký tự xuống dòng."""
    return tep.read_bytes().splitlines()


def bam_la(du_lieu: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + du_lieu).digest()


def bam_nut(trai: bytes, phai: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + trai + phai).digest()


def chuoi_bam(cac_dong: list[bytes]) -> list[bytes]:
    """Có sẵn. Chuỗi băm: h_0 = 32 byte 0, h_i = SHA-256(h_(i-1) || bam_la(dòng i)). Trả về [h_1, ..., h_n]."""
    h, ra = bytes(32), []
    for d in cac_dong:
        h = hashlib.sha256(h + bam_la(d)).digest()
        ra.append(h)
    return ra


def diem_kiem(cac_dong: list[bytes]) -> dict:
    """TODO T9. Trả về {"kich_thuoc": n, "dau_chuoi": hex của h_n, "goc_merkle": hex của goc_merkle(cac_dong)}.
    Nếu goc_merkle (T10) chưa làm, để "goc_merkle": None."""
    return {
        "kich_thuoc": len(cac_dong),
        "dau_chuoi": chuoi_bam(cac_dong)[-1].hex() if cac_dong else bytes(32).hex(),
        "goc_merkle": goc_merkle(cac_dong).hex(),
    }


def kiem_voi_nhan_chung(diem_cu: dict, cac_dong_moi: list[bytes]) -> tuple[bool, str]:
    """TODO T9. Nhật ký hiện tại có phải là bản cũ **chỉ được nối thêm** vào cuối không?
    Trả về (True, "") nếu đúng; (False, lý do) nếu nhật ký bị cắt cụt hoặc có dòng trong phần cũ bị sửa.
    Lý do là một câu tiếng Việt nói rõ đã phát hiện điều gì."""
    try:
        n = diem_cu["kich_thuoc"]
        dau_cu = bytes.fromhex(diem_cu["dau_chuoi"])
    except (KeyError, TypeError, ValueError):
        return False, "Điểm kiểm của nhân chứng thiếu kích thước hoặc mã băm hợp lệ."
    if not isinstance(n, int) or n < 0 or len(dau_cu) != 32:
        return False, "Điểm kiểm của nhân chứng có kích thước hoặc mã băm không hợp lệ."
    if len(cac_dong_moi) < n:
        return False, f"Nhật ký bị cắt cụt: nhân chứng giữ {n} dòng, hiện chỉ còn {len(cac_dong_moi)}."
    chuoi_moi = chuoi_bam(cac_dong_moi)
    dau_moi = chuoi_moi[n - 1] if n else bytes(32)
    if dau_moi != dau_cu:
        return False, "Nội dung trong phần nhật ký nhân chứng đã giữ bị sửa hoặc thay thế."
    return True, ""


def goc_merkle(cac_dong: list[bytes]) -> bytes:
    """TODO T10. Gốc cây Merkle theo quy ước ở đầu file."""
    n = len(cac_dong)
    if n == 0:
        return hashlib.sha256(b"").digest()
    if n == 1:
        return bam_la(cac_dong[0])
    k = 1 << (n.bit_length() - 1)
    if k == n:
        k >>= 1
    return bam_nut(goc_merkle(cac_dong[:k]), goc_merkle(cac_dong[k:]))


def bang_chung(cac_dong: list[bytes], i: int) -> list[bytes]:
    """TODO T10. Bằng chứng có mặt (inclusion proof) của lá thứ i (đếm từ 0): danh sách băm anh em từ dưới lên,
    đủ để người chỉ có lá i, i, n và gốc tự tính lại gốc. Độ dài không quá ceil(log2 n)."""
    n = len(cac_dong)
    if i < 0 or i >= n:
        raise IndexError("Chỉ số lá nằm ngoài cây Merkle.")
    if n == 1:
        return []
    k = 1 << (n.bit_length() - 1)
    if k == n:
        k >>= 1
    if i < k:
        return bang_chung(cac_dong[:k], i) + [goc_merkle(cac_dong[k:])]
    return bang_chung(cac_dong[k:], i - k) + [goc_merkle(cac_dong[:k])]


def kiem_bang_chung(du_lieu: bytes, i: int, n: int, bc: list[bytes], goc: bytes) -> bool:
    """TODO T10. Kiểm bằng chứng mà không cần các lá khác. Xem thuật toán ở RFC 9162 mục 2.1.3.2."""
    if not isinstance(n, int) or n <= 0 or not isinstance(i, int) or i < 0 or i >= n:
        return False
    if not isinstance(goc, bytes) or len(goc) != 32 or any(not isinstance(p, bytes) or len(p) != 32 for p in bc):
        return False
    # RFC 9162 §2.1.3.2: fn/sn encode the current subtree position and last leaf.
    fn, sn = i, n - 1
    r = bam_la(du_lieu)
    for sibling in bc:
        if sn == 0:
            return False
        if (fn & 1) == 1 or fn == sn:
            r = bam_nut(sibling, r)
            while fn != 0 and (fn & 1) == 0:
                fn >>= 1
                sn >>= 1
        else:
            r = bam_nut(r, sibling)
        fn >>= 1
        sn >>= 1
    return sn == 0 and r == goc


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--niem", action="store_true", help="ghi điểm kiểm ra cong-nghe/diem-kiem.json")
    ap.add_argument("--kiem", help="file điểm kiểm do nhân chứng giữ")
    ap.add_argument("--tep", default=str(NHAT_KY), help="file nhật ký cần kiểm (mặc định du-lieu/nhat-ky-tro-ly.csv)")
    a = ap.parse_args()
    dong = doc_dong(Path(a.tep))
    if a.niem:
        dk = diem_kiem(dong)
        DIEM_KIEM.write_text(json.dumps(dk, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(dk, ensure_ascii=False, indent=2))
        print(f"Đã ghi {DIEM_KIEM.relative_to(GOC_REPO)}. Gửi file này cho nhóm bạn làm nhân chứng.")
        return 0
    if a.kiem:
        ok, ly_do = kiem_voi_nhan_chung(json.loads(Path(a.kiem).read_text(encoding="utf-8")), dong)
        print("✓ Nhật ký chỉ được nối thêm so với điểm kiểm." if ok else f"✗ {ly_do}")
        return 0 if ok else 1
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
