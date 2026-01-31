import streamlit as st
import time
import random
import math
import os
import csv  # ### NGOÀI GIÁO TRÌNH ###: Thư viện này giúp xử lý file CSV chuẩn xác hơn cách dùng open() và split() thủ công

# ==============================================================================
# 1. KHAI BÁO CẤU HÌNH & BIẾN DÙNG CHUNG
# ==============================================================================
st.set_page_config(page_title="Python Master", page_icon="🐍", layout="wide")

thu_muc_hien_tai = os.path.dirname(os.path.abspath(__file__))

# Tên các file cần dùng
file_du_lieu = "DATA 9.csv" 
anh_nen = "background.jpg"
nhac_dung = "correct.mp3"
nhac_sai  = "wrong.mp3"

# Danh sách câu khen ngợi
ds_khen = [
    "Đỉnh nóc kịch trần! Bay phấp phới! 🌪️",
    "Mười điểm! Mười điểm về chỗ! 💯",
    "Ao trình! Quá ghê gớm! 😎",
    "Thần thái của một Senior Developer! 💻",
    "Code như rồng bay phượng múa! 🐉",
    "Tuyệt vời ông mặt trời! ☀️",
    "Không thể cản phá! 🚀",
    "Ảo ma Canada! 🇨🇦",
    "Bing Chilling! Quá đẳng cấp! 🍦",
    "Đúng là con nhà người ta! 👏"
]

# Danh sách câu an ủi
ds_che = [
    "Ối dồi ôi! Toang rồi ông giáo ạ! 🥀",
    "Sai một ly, đi một dặm! Cẩn thận nha! 🏃",
    "Kiếp nạn thứ 82! Thử lại đi nào! 🌩️",
    "Bình tĩnh, tự tin, đừng cay cú! 😤",
    "Thất bại là mẹ thành công! 😅",
    "Xu cà na! Chọn lại đi nào! 🥥",
    "Gà quá! Tập trung vào bạn ơi! 🐔",
    "Code bug rồi! Debug lại tâm hồn đi! 🐞",
    "Chưa đúng đâu, đừng đoán mò! 🔮",
    "Thua keo này ta bày keo khác! 💪"
]

# Tạo danh sách tên ảnh
ds_anh_thuong = []
for i in range(1, 8):
    ten = f"bt{i}.jpg"
    ds_anh_thuong.append(ten)

ds_anh_vui = []
for i in range(1, 5):
    ten = f"happy{i}.jpg"
    ds_anh_vui.append(ten)

ds_anh_buon = []
for i in range(1, 4):
    ten = f"sad{i}.jpg"
    ds_anh_buon.append(ten)

ds_anh_sua_bai = ds_anh_thuong 

# ==============================================================================
# 2. CÁC HÀM HỖ TRỢ (FUNCTION)
# ==============================================================================
def lay_duong_dan(ten_file):
    return os.path.join(thu_muc_hien_tai, ten_file)

def chon_anh_theo_cam_xuc(cam_xuc):
    list_anh = []
    if cam_xuc == "happy":
        list_anh = ds_anh_vui
    elif cam_xuc == "sad":
        list_anh = ds_anh_buon
    elif cam_xuc == "fix":
        list_anh = ds_anh_sua_bai
    else:
        list_anh = ds_anh_thuong
    
    if len(list_anh) > 0:
        anh_duoc_chon = random.choice(list_anh)
        return lay_duong_dan(anh_duoc_chon)
    else:
        return None

def hien_anh(duong_dan_anh):
    if duong_dan_anh and os.path.exists(duong_dan_anh):
        st.image(duong_dan_anh, width=220)
    else:
        st.caption("🤖 (Đang tải ảnh...)")

def bat_nhac(ten_file_nhac):
    duong_dan = lay_duong_dan(ten_file_nhac)
    if os.path.exists(duong_dan):
        st.audio(duong_dan, format="audio/mp3", autoplay=True)

def xep_hang_game_thu(so_bai):
    sl = len(so_bai)
    if sl <= 0: return "🛠️ Robot Tập Sự"
    elif sl <= 3: return "🥉 Lập Trình Viên F0"
    elif sl <= 7: return "🥈 Coder Tập Sự"
    elif sl <= 12: return "🥇 Chiến Binh Python"
    elif sl <= 18: return "💎 Chuyên Gia AI"
    elif sl <= 25: return "🏆 TRÙM CUỐI PYTHON"
    else: return "👑 HUYỀN THOẠI CODE DẠO"

def ve_thanh_mau(mau_hien_tai):
    tim_do = "❤️" * mau_hien_tai
    tim_den = "🖤" * (10 - mau_hien_tai)
    return tim_do + tim_den

# ==============================================================================
# 3. XỬ LÝ DỮ LIỆU BÀI HỌC
# ==============================================================================
danh_sach_uu_tien = [
    "Biến", "Bien", "Toán tử", "ToanTu", "Biến/Toán tử",
    "Chuỗi", "Chuoi",
    "List", "Tuple", "Set", "Dict", "Dictionary",
    "If/Else", "If/else", "Rẽ nhánh",
    "Vong lap", "Vòng lặp", "Loop",
    "Ham", "Hàm", "Function",
    "Module",
    "File", "Xử lý File",
    "NgoaiLe", "Ngoại lệ",
    "Numpy", "NumPy",
    "Matplotlib", "Đồ họa"
]

ten_hien_thi_bai_hoc = {
    "Biến": "Bài 1: Biến (Variables)", "Bien": "Bài 1: Biến",
    "Toán tử": "Bài 2: Toán tử", "ToanTu": "Bài 2: Toán tử", 
    "Biến/Toán tử": "Bài 1+2: Tổng hợp Biến & Toán tử",
    "Chuỗi": "Bài 3: Chuỗi (String)", "Chuoi": "Bài 3: Chuỗi",
    "List": "Bài 4: List (Danh sách)",
    "Tuple": "Bài 5: Tuple",
    "Set": "Bài 6: Set (Tập hợp)",
    "Dict": "Bài 7: Dictionary (Từ điển)",
    "If/Else": "Bài 8: Rẽ nhánh (If-Else)", "If/else": "Bài 8: Rẽ nhánh",
    "Vong lap": "Bài 9: Vòng lặp (Loop)", "Vòng lặp": "Bài 9: Vòng lặp", "Loop": "Bài 9: Loop",
    "Ham": "Bài 10: Hàm (Function)", "Hàm": "Bài 10: Hàm",
    "Module": "Bài 11: Module & Thư viện",
    "File": "Bài 12: Xử lý File",
    "NgoaiLe": "Bài 13: Ngoại lệ (Try/Except)", "Ngoại lệ": "Bài 13: Ngoại lệ",
    "Numpy": "Bài 14: NumPy Array", "NumPy": "Bài 14: NumPy",
    "Matplotlib": "Bài 15: Đồ họa Matplotlib"
}

@st.cache_data
def doc_file_csv():
    # ### NGOÀI GIÁO TRÌNH ###: Hàm này được viết lại để thay thế Pandas
    full_path = lay_duong_dan(file_du_lieu)
    danh_sach_ket_qua = [] 
    
    try:
        # Mở file CSV ra để đọc với encoding utf-8-sig (để đọc tiếng Việt không lỗi)
        with open(full_path, mode='r', encoding='utf-8-sig') as f:
            
            # ### NGOÀI GIÁO TRÌNH ###: csv.DictReader biến mỗi dòng trong file thành một từ điển (Dictionary)
            # Nó tự lấy dòng đầu tiên làm tiêu đề cột (Key) luôn, rất tiện.
            reader = csv.DictReader(f)
            
            # Duyệt qua từng dòng (bây giờ mỗi dòng là 1 dictionary)
            for dong in reader:
                # Kiểm tra nếu cột 'De_bai' và 'Dap_an' có dữ liệu (không bị rỗng)
                if dong['De_bai'] and dong['Dap_an']:
                    danh_sach_ket_qua.append(dong)
                    
        return danh_sach_ket_qua
        
    except Exception as loi:
        st.error(f"Lỗi rồi: Không đọc được file '{file_du_lieu}'. ({loi})")
        return []

def tao_bien_nho():
    if 'ten_nguoi_choi' not in st.session_state: st.session_state.ten_nguoi_choi = ""
    if 'so_mang' not in st.session_state: st.session_state.so_mang = 10
    if 'ds_bai_da_xong' not in st.session_state: st.session_state.ds_bai_da_xong = [] 
    if 'ds_cau_sai' not in st.session_state: st.session_state.ds_cau_sai = []
    if 'man_hinh_hien_tai' not in st.session_state: st.session_state.man_hinh_hien_tai = 'dang_nhap'
    if 'ds_cau_hoi_dang_lam' not in st.session_state: st.session_state.ds_cau_hoi_dang_lam = []
    if 'diem_so' not in st.session_state: st.session_state.diem_so = 0
    if 'chuoi_thang' not in st.session_state: st.session_state.chuoi_thang = 0
    if 'am_thanh_can_phat' not in st.session_state: st.session_state.am_thanh_can_phat = None
    if 'da_tra_loi' not in st.session_state: st.session_state.da_tra_loi = False 
    if 'ket_qua_vua_roi' not in st.session_state: st.session_state.ket_qua_vua_roi = {}
    if 'cam_xuc_hien_tai' not in st.session_state: st.session_state.cam_xuc_hien_tai = "normal"
    if 'anh_dang_hien' not in st.session_state: st.session_state.anh_dang_hien = ""
    if 'menu_bai_hoc' not in st.session_state: st.session_state.menu_bai_hoc = []
    if 'id_bai_dang_hoc' not in st.session_state: st.session_state.id_bai_dang_hoc = ""

def lay_uu_tien(ten):
    if ten in danh_sach_uu_tien:
        return danh_sach_uu_tien.index(ten)
    else:
        return 99

def lay_ds_bai_hoc(danh_sach_du_lieu):
    # ### KỸ THUẬT CƠ BẢN ###: Viết lại dùng vòng lặp for và if (Logic cơ bản) thay vì các hàm lọc của Pandas
    ket_qua = []
    if not danh_sach_du_lieu: return []
    
    # 1. Lọc ra danh sách tên chủ đề (không trùng lặp)
    ds_chu_de_sach = []
    for dong in danh_sach_du_lieu:
        # ### NGOÀI GIÁO TRÌNH ###: .strip() dùng để cắt khoảng trắng thừa 2 đầu
        ten_chu_de = dong['Chu_de'].strip()
        # Nếu chưa có trong danh sách thì thêm vào (logic tìm unique)
        if ten_chu_de not in ds_chu_de_sach:
            ds_chu_de_sach.append(ten_chu_de)
    
    # 2. Sắp xếp thứ tự
    ds_chu_de_sach.sort(key=lay_uu_tien)

    SO_CAU_MOI_PHAN = 15 

    for chu_de in ds_chu_de_sach:
        # 3. Đếm số câu hỏi của chủ đề này bằng vòng lặp (Thay vì hàm value_counts() của Pandas)
        dem_so_cau = 0
        for dong in danh_sach_du_lieu:
            if dong['Chu_de'].strip() == chu_de:
                dem_so_cau += 1
        
        if dem_so_cau > 0:
            so_phan = math.ceil(dem_so_cau / SO_CAU_MOI_PHAN)
            ten_dep = ten_hien_thi_bai_hoc.get(chu_de, chu_de)
            
            for k in range(1, so_phan + 1):
                bai_moi = {
                    "ma_bai": f"{chu_de}_{k}", 
                    "ten_hien_thi": f"{ten_dep} (Phần {k})", 
                    "chu_de_goc": chu_de, 
                    "phan_so": k,
                    "kich_thuoc_phan": SO_CAU_MOI_PHAN
                }
                ket_qua.append(bai_moi)
    return ket_qua

def lay_cau_hoi_cho_bai(danh_sach_du_lieu, thong_tin):
    # ### KỸ THUẬT CƠ BẢN ###: Viết lại dùng vòng lặp for để lọc câu hỏi
    chu_de_can_lay = thong_tin['chu_de_goc']
    
    # 1. Lọc lấy tất cả câu hỏi thuộc chủ đề
    ds_loc = []
    for dong in danh_sach_du_lieu:
        if dong['Chu_de'].strip() == chu_de_can_lay:
            ds_loc.append(dong)
            
    # 2. Cắt lấy đúng phần (Part) cần thiết
    phan = thong_tin['phan_so']
    size = thong_tin['kich_thuoc_phan']
    
    bat_dau = (phan - 1) * size
    ket_thuc = bat_dau + size
    
    # ### NGOÀI GIÁO TRÌNH ###: Kỹ thuật Slicing (Cắt danh sách) ds[start:end]
    ds_ket_qua = ds_loc[bat_dau : ket_thuc]
    
    # 3. Trộn ngẫu nhiên
    random.shuffle(ds_ket_qua)
    return ds_ket_qua

# ==============================================================================
# 4. LOGIC CHẠY GAME
# ==============================================================================
def cap_nhat_anh(cam_xuc=None):
    if cam_xuc: 
        st.session_state.cam_xuc_hien_tai = cam_xuc
    st.session_state.anh_dang_hien = chon_anh_theo_cam_xuc(st.session_state.cam_xuc_hien_tai)

def hien_thi_cau_hoi(cau_hoi, che_do):
    if not st.session_state.anh_dang_hien: 
        cap_nhat_anh("normal")
    
    cot1, cot2 = st.columns([1, 3], gap="medium")
    
    with cot1:
        hien_anh(st.session_state.anh_dang_hien)
        rank_hien_tai = xep_hang_game_thu(st.session_state.ds_bai_da_xong)
        st.markdown(f"<div style='text-align:center; font-weight:bold; color:#E63946; font-size:18px'>{rank_hien_tai}</div>", unsafe_allow_html=True)
    
    with cot2:
        with st.container(border=True):
            diem, chuoi = st.columns(2)
            diem.metric("Điểm EXP", st.session_state.diem_so)
            
            if st.session_state.chuoi_thang > 1:
                chuoi.metric("Chuỗi thắng", f"🔥 {st.session_state.chuoi_thang}")
            else:
                chuoi.metric("Chuỗi thắng", st.session_state.chuoi_thang)

            # Nếu chưa trả lời thì hiện câu hỏi
            if not st.session_state.da_tra_loi:
                st.markdown(f"**{cau_hoi['De_bai']}**")
                
                # ### KỸ THUẬT CƠ BẢN ###: Kiểm tra tồn tại và khác rỗng bằng if, thay vì pd.notna() của Pandas
                if cau_hoi.get('Code_mau') and cau_hoi['Code_mau'] != '': 
                    st.code(cau_hoi['Code_mau'])
                
                loai_cau = str(cau_hoi.get('Loai_cau', '')).strip().lower()
                
                la_dien_khuyet = False
                if 'dien' in loai_cau: la_dien_khuyet = True
                if 'điền' in loai_cau: la_dien_khuyet = True

                if la_dien_khuyet:
                    st.info("✍️ Thử thách gõ phím: Nhập đáp án CHÍNH XÁC (Python phân biệt hoa/thường):")
                    cau_tra_loi = st.text_input("Đáp án của bạn:", key=f"input_{cau_hoi['ID']}")
                    st.button("CHỐT ĐÁP ÁN 🚀", type="primary", use_container_width=True, 
                              on_click=kiem_tra_dap_an, args=(cau_tra_loi, cau_hoi, che_do))
                
                else:
                    # Xử lý trắc nghiệm
                    with st.form(f"form_{cau_hoi['ID']}"):
                        cac_lua_chon = []
                        # ### KỸ THUẬT CƠ BẢN ###: Kiểm tra chuỗi khác rỗng thủ công
                        if cau_hoi.get('Cau_A') and cau_hoi['Cau_A'] != '': cac_lua_chon.append(cau_hoi['Cau_A'])
                        if cau_hoi.get('Cau_B') and cau_hoi['Cau_B'] != '': cac_lua_chon.append(cau_hoi['Cau_B'])
                        if cau_hoi.get('Cau_C') and cau_hoi['Cau_C'] != '': cac_lua_chon.append(cau_hoi['Cau_C'])
                        if cau_hoi.get('Cau_D') and cau_hoi['Cau_D'] != '': cac_lua_chon.append(cau_hoi['Cau_D'])
                        
                        ds_hien_thi = []
                        for i, lua_chon in enumerate(cac_lua_chon):
                            chu_cai = chr(65+i) # A, B, C, D
                            dong_chu = f"{chu_cai}. {str(lua_chon)}"
                            ds_hien_thi.append(dong_chu)

                        chon = st.radio("Chọn đáp án đúng:", ds_hien_thi, index=None)
                        st.form_submit_button("CHỐT ĐÁP ÁN 🚀", type="primary", use_container_width=True, 
                                              on_click=kiem_tra_dap_an, args=(chon, cau_hoi, che_do))
            else:
                # Đã trả lời rồi thì hiện kết quả
                if st.session_state.am_thanh_can_phat:
                    bat_nhac(st.session_state.am_thanh_can_phat)
                    st.session_state.am_thanh_can_phat = None
                
                kq = st.session_state.ket_qua_vua_roi
                
                if kq['dung']:
                    loi_khen = random.choice(ds_khen)
                    st.success(f"🎉 {loi_khen} (+10 EXP)")
                    st.balloons()
                else:
                    loi_che = random.choice(ds_che)
                    st.error(f"❌ {loi_che} (Mất 1 ❤️)")
                    st.markdown(f"👉 Đáp án đúng phải là: **{kq['dap_an_dung']}**")
                    st.snow()
                
                if kq.get('giai_thich') and kq['giai_thich'] != '':
                    with st.expander("🔎 Tại sao lại thế? (Giải thích)", expanded=True):
                        st.write(kq['giai_thich'])
                
                st.button("CÂU TIẾP THEO ➡️", type="primary", use_container_width=True, on_click=chuyen_cau_moi)

def kiem_tra_dap_an(cau_tra_loi, cau_hoi, che_do):
    if not cau_tra_loi: return 
    
    st.session_state.da_tra_loi = True
    
    loai_cau = str(cau_hoi.get('Loai_cau', '')).strip().lower()
    dap_an_chuan = str(cau_hoi['Dap_an']).strip()
    ket_qua_dung = False
    
    la_dien_khuyet = False
    if 'dien' in loai_cau: la_dien_khuyet = True
    if 'điền' in loai_cau: la_dien_khuyet = True

    if la_dien_khuyet:
        user_clean = str(cau_tra_loi).strip() 
        chuan_clean = dap_an_chuan.strip()
        if user_clean == chuan_clean:
            ket_qua_dung = True
    else:
        user_char = str(cau_tra_loi).strip()[0].upper()
        chuan_char = dap_an_chuan[0].upper()
        if user_char == chuan_char:
            ket_qua_dung = True

    if ket_qua_dung:
        st.session_state.diem_so += 10
        st.session_state.chuoi_thang += 1
        st.session_state.am_thanh_can_phat = nhac_dung
        
        if st.session_state.chuoi_thang % 5 == 0:
            if st.session_state.so_mang < 10:
                st.session_state.so_mang += 1
                st.toast("🎁 Chuỗi thắng liên hoàn! Thưởng nóng +1 Tim ❤️")
        
        if che_do == 'luyen_tap':
             if cau_hoi['ID'] in st.session_state.ds_cau_sai:
                st.session_state.ds_cau_sai.remove(cau_hoi['ID'])
        
        cap_nhat_anh("happy")
    else:
        st.session_state.chuoi_thang = 0
        st.session_state.am_thanh_can_phat = nhac_sai
        
        if che_do == 'dang_hoc':
            st.session_state.so_mang -= 1
            if cau_hoi['ID'] not in st.session_state.ds_cau_sai:
                st.session_state.ds_cau_sai.append(cau_hoi['ID'])
        
        cap_nhat_anh("sad")
        
    st.session_state.ket_qua_vua_roi = {
        "dung": ket_qua_dung, 
        "dap_an_dung": dap_an_chuan, 
        "giai_thich": cau_hoi.get('Giai_thich_chi_tiet', '')
    }

def chuyen_cau_moi():
    st.session_state.da_tra_loi = False
    
    che_do_anh = "normal"
    if st.session_state.man_hinh_hien_tai == 'luyen_tap':
        che_do_anh = "fix"
    cap_nhat_anh(che_do_anh)
    
    if len(st.session_state.ds_cau_hoi_dang_lam) > 0:
        st.session_state.ds_cau_hoi_dang_lam.pop(0)
    
    if st.session_state.so_mang <= 0:
        st.session_state.man_hinh_hien_tai = 'trang_chu'

# ==============================================================================
# 5. CHƯƠNG TRÌNH CHÍNH (MAIN)
# ==============================================================================
def main():
    duong_dan_bg = lay_duong_dan(anh_nen)
    if os.path.exists(duong_dan_bg):
        st.sidebar.image(duong_dan_bg, caption="Python Master", use_container_width=True)

    # Đọc dữ liệu (Đã đổi sang biến List thay vì DataFrame)
    bang_du_lieu = doc_file_csv()
    if not bang_du_lieu:
        st.warning(f"⚠️ Chưa có file '{file_du_lieu}'. Upload lên đi Leader!")
        return
    
    tao_bien_nho()
    
    if not st.session_state.menu_bai_hoc:
        st.session_state.menu_bai_hoc = lay_ds_bai_hoc(bang_du_lieu)
    ds_bai_hoc = st.session_state.menu_bai_hoc
    
    # --- MENU BÊN TRÁI (SIDEBAR) ---
    if st.session_state.man_hinh_hien_tai != 'dang_nhap':
        with st.sidebar:
            st.divider()
            st.write(f"👤 **{st.session_state.ten_nguoi_choi}**")
            st.write(f"🎖️ Rank: **{xep_hang_game_thu(st.session_state.ds_bai_da_xong)}**")
            st.write(f"❤️ Máu: {st.session_state.so_mang}/10")
            st.progress(st.session_state.so_mang / 10)
            
            st.divider()
            st.write("🗺️ **BẢN ĐỒ HỌC TẬP:**")
            
            for i, bai in enumerate(ds_bai_hoc):
                da_xong = False
                if bai['ma_bai'] in st.session_state.ds_bai_da_xong:
                    da_xong = True
                
                icon = "📖"
                if da_xong:
                    icon = "✅"
                
                nhan_nut = f"{icon} {bai['ten_hien_thi']}"
                key_nut = f"btn_{bai['ma_bai']}_{i}"
                
                if st.button(nhan_nut, key=key_nut, use_container_width=True):
                    if st.session_state.so_mang > 0:
                        st.session_state.ds_cau_hoi_dang_lam = lay_cau_hoi_cho_bai(bang_du_lieu, bai)
                        st.session_state.tieu_de_bai_hoc = bai['ten_hien_thi']
                        st.session_state.id_bai_dang_hoc = bai['ma_bai']
                        st.session_state.da_tra_loi = False
                        cap_nhat_anh("normal")
                        st.session_state.man_hinh_hien_tai = 'dang_hoc'
                        st.rerun()
                    else: 
                        st.error("Hết máu rồi! Vào phòng Hồi sức đê!")
            
            st.divider()
            so_luong_sai = len(st.session_state.ds_cau_sai)
            
            can_hoi_suc = False
            if so_luong_sai > 0: can_hoi_suc = True
            if st.session_state.so_mang == 0: can_hoi_suc = True
                
            if can_hoi_suc:
                label_hoi_suc = f"🚑 Phòng Hồi Sức ({so_luong_sai} câu)"
                if st.button(label_hoi_suc, type="primary"):
                    # ### KỸ THUẬT CƠ BẢN ###: Lọc danh sách câu sai bằng vòng lặp thủ công
                    ds_on_tap = []
                    for dong in bang_du_lieu:
                        if dong['ID'] in st.session_state.ds_cau_sai:
                            ds_on_tap.append(dong)
                    
                    sl_lay = min(10, len(ds_on_tap))
                    # ### KỸ THUẬT CƠ BẢN ###: Đảm bảo số lượng lấy > 0 để tránh lỗi random
                    if sl_lay > 0:
                        st.session_state.ds_cau_hoi_dang_lam = random.sample(ds_on_tap, sl_lay)
                    else:
                        st.session_state.ds_cau_hoi_dang_lam = []
                    
                    st.session_state.chuoi_thang = 0
                    st.session_state.da_tra_loi = False
                    st.session_state.so_mang = 5 
                    cap_nhat_anh("fix")
                    st.session_state.man_hinh_hien_tai = 'luyen_tap'
                    st.rerun()
            
            if st.button("Đăng xuất"):
                st.session_state.man_hinh_hien_tai = 'dang_nhap'
                st.rerun()

    # --- MÀN HÌNH ĐĂNG NHẬP ---
    if st.session_state.man_hinh_hien_tai == 'dang_nhap':
        c1, c2, c3 = st.columns([1, 1.5, 1])
        with c2:
            if not st.session_state.anh_dang_hien: 
                cap_nhat_anh("normal")
            st.image(st.session_state.anh_dang_hien, width=250)
            st.title("PYTHON MASTER RPG")
            with st.form("login_form"):
                ten = st.text_input("Nhập tên Chiến binh:")
                if st.form_submit_button("CHIẾN THÔI 🔥", use_container_width=True) and ten:
                    st.session_state.ten_nguoi_choi = ten
                    st.session_state.man_hinh_hien_tai = 'trang_chu'
                    cap_nhat_anh("normal")
                    st.rerun()

    # --- MÀN HÌNH TRANG CHỦ ---
    elif st.session_state.man_hinh_hien_tai == 'trang_chu':
        c1, c2 = st.columns([1, 2], gap="large")
        with c1: 
            if not st.session_state.anh_dang_hien: 
                cap_nhat_anh("normal")
            st.image(st.session_state.anh_dang_hien, width=220)
        with c2:
            st.info(f"👋 Chào **{st.session_state.ten_nguoi_choi}**! Sẵn sàng 'phá đảo' chưa?")
            st.write("👉 Chọn một Bài học bên tay trái để bắt đầu.")
            st.write("👉 Hoàn thành 100% câu hỏi để lấy dấu tick xanh ✅.")
            st.write(f"🎖️ Danh hiệu hiện tại: **{xep_hang_game_thu(st.session_state.ds_bai_da_xong)}**")

    # --- MÀN HÌNH ĐANG HỌC HOẶC LUYỆN TẬP ---
    elif st.session_state.man_hinh_hien_tai in ['dang_hoc', 'luyen_tap']:
        if len(st.session_state.ds_cau_hoi_dang_lam) == 0:
            st.balloons()
            st.success("🎉 CHÚC MỪNG! BẠN ĐÃ HOÀN THÀNH NHIỆM VỤ! 🥂")
            
            if st.session_state.man_hinh_hien_tai == 'dang_hoc':
                bai_id = st.session_state.id_bai_dang_hoc
                if bai_id:
                    if bai_id not in st.session_state.ds_bai_da_xong:
                        st.session_state.ds_bai_da_xong.append(bai_id)
                        st.toast(f"✅ Đã chinh phục: {st.session_state.tieu_de_bai_hoc}")
                        time.sleep(1.5)
                        st.rerun()
            
            if st.button("Về Căn Cứ"):
                st.session_state.man_hinh_hien_tai = 'trang_chu'
                st.rerun()
        else:
            tieu_de = "PHÒNG HỒI SỨC"
            if st.session_state.man_hinh_hien_tai == 'dang_hoc':
                tieu_de = st.session_state.tieu_de_bai_hoc
            
            st.caption(f"⚔️ Đang chiến đấu: {tieu_de}")
            sl_con_lai = len(st.session_state.ds_cau_hoi_dang_lam)
            st.progress(max(0.01, 1.0 - (sl_con_lai/15))) 
            
            cau_hoi_hien_tai = st.session_state.ds_cau_hoi_dang_lam[0]
            hien_thi_cau_hoi(cau_hoi_hien_tai, st.session_state.man_hinh_hien_tai)

if __name__ == "__main__":
    main()
