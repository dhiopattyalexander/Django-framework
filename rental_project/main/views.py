from django.shortcuts import render, redirect
from .models import Game
import random
from datetime import datetime, timedelta  # Wajib ada untuk hitung deadline waktu

# ==========================================
# 1. DATA STATIC (PROFILE, GAMES, PAKET)
# ==========================================

PROFILE = {
    'nama': 'NF Rental',
    'headline': 'Level Up Hiburanmu Bersama NF Rental!',
    'deskripsi': 'Rental Console Terbaik dari Mahasiswa STT-NF.',
}

FAS_REGULER = [
    'TV 4K HDR 43 Inch', 
    'Full AC', 
    'Beanbag Nyaman', 
    'Wifi Kencang', 
    'Charger Outlet'
]

FAS_VIP = [
    'Private Room Kedap Suara', 
    'TV Big Screen 65 Inch', 
    'Sofa Kulit Recliner', 
    'Soundbar Dolby Atmos', 
    'Kapasitas 5-7 Orang', 
    'Karaoke System (2 Wireless Mic)', 
    'Wifi & Charger', 
    'Board Game (Uno/Kartu)'
]

PAKET_PS5 = [
    {
        'tipe': 'Regular Room PS5',
        'harga': 'Rp 25.000 / Jam',
        'paket_3jam': 'Rp 70.000',
        'fasilitas': FAS_REGULER + ['2 DualSense Controller', 'Game Digital PS5'],
        'vip': False
    },
    {
        'tipe': 'VIP Room PS5 👑',
        'harga': 'Rp 60.000 / Jam',
        'paket_3jam': 'Rp 155.000',
        'fasilitas': FAS_VIP + ['4 DualSense Controller', 'Game Digital PS5 Lengkap'],
        'vip': True
    },
]

PAKET_NS2 = [
    {
        'tipe': 'Regular Room NS2',
        'harga': 'Rp 20.000 / Jam',
        'paket_3jam': 'Rp 55.000',
        'fasilitas': FAS_REGULER + ['Joy-Con Pair + Grip', 'Game Cartridge Pilihan'],
        'vip': False
    },
    {
        'tipe': 'VIP Room NS2 👑',
        'harga': 'Rp 50.000 / Jam',
        'paket_3jam': 'Rp 130.000',
        'fasilitas': FAS_VIP + ['Joy-Con + Pro Controller', 'Game Cartridge Lengkap'],
        'vip': True
    },
]

DOOR_TO_DOOR = [
    {
        'nama': 'PS5 Home Experience',
        'console': 'PlayStation 5',
        'harga': 'Rp 250.000 / 24 Jam',
        'deskripsi': 'Bawa pulang keseruan PS5 ke rumahmu!',
        'fasilitas': ['1 Unit Console PS5 Disc', '2 DualSense Controller', '10 Game Digital', 'Tas Travel', 'Kabel HDMI 2.1'],
        'vip': True
    },
    {
        'nama': 'Switch 2 Travel Pack',
        'console': 'Nintendo Switch 2',
        'harga': 'Rp 200.000 / 24 Jam',
        'deskripsi': 'Console hybrid asik buat dibawa traveling.',
        'fasilitas': ['1 Unit Console NS2', 'Docking Station', 'Joy-Con Pair + Grip', 'Tas Hard Case', 'Game Cartridge'],
        'vip': True
    }
]

# ==========================================
# 2. VIEW STANDARD (HOME, KATALOG, DLL)
# ==========================================

def home(request):
    return render(request, 'main/home.html', {'profile': PROFILE})

def fasilitas(request):
    context = {
        'fasilitas_reguler': FAS_REGULER,
        'fasilitas_vip': FAS_VIP
    }
    return render(request, 'main/fasilitas.html', context)

def katalog_ps5(request):
    dtd_ps5 = [p for p in DOOR_TO_DOOR if p['console'] == 'PlayStation 5']
    return render(request, 'main/katalog_ps5.html', {'room_paket': PAKET_PS5, 'dtd_paket': dtd_ps5})

def katalog_ns2(request):
    dtd_ns2 = [p for p in DOOR_TO_DOOR if p['console'] == 'Nintendo Switch 2']
    return render(request, 'main/katalog_ns2.html', {'room_paket': PAKET_NS2, 'dtd_paket': dtd_ns2})

def games(request):
    daftar_games = Game.objects.all()
    return render(request, 'main/games.html', {'daftar_games': daftar_games})

def tentang_kami(request):
    return render(request, 'main/tentang_kami.html', {'profile': PROFILE})

def hubungi_kami(request):
    return render(request, 'main/hubungi_kami.html')


# ==========================================
# 3. LOGIKA BOOKING & PAYMENT (CORE LOGIC)
# ==========================================

def booking(request):
    """
    Menangani Form Input & Menghitung Biaya.
    Output: Render halaman Payment (bukan langsung sukses).
    """
    
    # --- GET: User Klik Paket (Tampilkan Form) ---
    if request.method == 'GET' and 'tipe' in request.GET:
        tipe_booking = request.GET.get('tipe')
        harga_dasar = 0
        is_door_to_door = False
        
        # Logika Set Harga Awal
        if 'Door-to-Door' in tipe_booking:
            is_door_to_door = True
            if 'PS5' in tipe_booking: harga_dasar = 250000
            elif 'Switch' in tipe_booking: harga_dasar = 200000
        elif 'VIP Room' in tipe_booking:
            if 'PS5' in tipe_booking: harga_dasar = 60000
            elif 'NS2' in tipe_booking: harga_dasar = 50000
        elif 'Regular Room' in tipe_booking:
            if 'PS5' in tipe_booking: harga_dasar = 25000
            elif 'NS2' in tipe_booking: harga_dasar = 20000

        context = {
            'tipe': tipe_booking,
            'harga': harga_dasar,
            'is_door_to_door': is_door_to_door
        }
        return render(request, 'main/booking_form.html', context)

    # --- POST: User Submit Form (Hitung & Lempar ke Payment) ---
    if request.method == 'POST':
        # 1. Tangkap Data
        data = {
            'nama': request.POST.get('nama'),
            'usia': request.POST.get('usia'),
            'email': request.POST.get('email'),
            'telepon': request.POST.get('telepon'),
            'tipe': request.POST.get('tipe'),
            'durasi': int(request.POST.get('durasi')),
            'harga_dasar': int(request.POST.get('harga_dasar')),
            'alamat': request.POST.get('alamat', '-'),
            'layanan_antar': request.POST.get('layanan_antar', '-'),
            'tanggal': request.POST.get('tanggal'), 
            'metode_pembayaran': request.POST.get('metode_pembayaran'),
        }

        # 2. Hitung Harga & Diskon
        total_harga = data['harga_dasar'] * data['durasi']
        diskon = 0
        info_diskon = ""

        if 'Door-to-Door' in data['tipe']:
            if data['durasi'] > 1:
                diskon = int(total_harga * 0.40)
                info_diskon = "Diskon 40% (Sewa > 1 Hari)"
        else:
            if data['durasi'] > 3:
                diskon = int(total_harga * 0.15)
                info_diskon = "Diskon 15% (Main > 3 Jam)"
        
        total_bayar = total_harga - diskon

        # 3. Generate Nomor Ruangan (Agar konsisten sampai struk akhir)
        nomor_ruangan = "-"
        if 'Door-to-Door' not in data['tipe']:
            if 'Regular' in data['tipe']:
                nomor_ruangan = f"Regular Room {random.randint(1, 15)}"
            elif 'VIP' in data['tipe']:
                nomor_ruangan = f"VIP Room {random.randint(1, 8)}"

        # 4. Hitung Deadline Pembayaran (Logic Pengganti JS)
        # Batas waktu 1 jam dari sekarang
        deadline_time = datetime.now() + timedelta(hours=1)
        
        # 5. Update Context untuk dikirim ke Payment
        data.update({
            'total_harga': total_harga,
            'diskon': diskon,
            'total_bayar': total_bayar,
            'info_diskon': info_diskon,
            'nomor_ruangan': nomor_ruangan,
            'deadline_jam': deadline_time.strftime("%H:%M"), # Contoh: 14:30
            'deadline_tanggal': deadline_time.strftime("%d-%m-%Y"),
            # Flag boolean untuk template
            'is_door_to_door': 'Door-to-Door' in data['tipe']
        })

        # Render Payment (Data dikirim sebagai context)
        return render(request, 'main/payment.html', data)

    # Default jika akses halaman booking tanpa parameter
    context = {
        'paket_ps5': PAKET_PS5,
        'paket_ns2': PAKET_NS2,
        'dtd_paket': DOOR_TO_DOOR
    }
    return render(request, 'main/booking.html', context)


def process_payment(request):
    if request.method == 'POST':
        # 1. Ambil Data Hidden & Konversi Tipe Data
        # Default value '-' penting agar tidak muncul 'None' di HTML
        
        is_dtd_string = request.POST.get('is_door_to_door', 'False')
        is_door_to_door = is_dtd_string == 'True'

        context = {
            'nama': request.POST.get('nama'),
            'email': request.POST.get('email'),
            'tipe': request.POST.get('tipe'),
            'tanggal': request.POST.get('tanggal'),
            'metode_pembayaran': request.POST.get('metode_pembayaran'),
            
            # Pastikan Numeric dikonversi ke Int agar bisa dihitung/format
            'durasi': request.POST.get('durasi'), 
            'total_harga': request.POST.get('total_harga'),
            'total_bayar': request.POST.get('total_bayar'),
            'diskon': int(request.POST.get('diskon', 0)), # Default 0 jika kosong
            
            'info_diskon': request.POST.get('info_diskon', ''),
            
            # Handle nilai 'None' menjadi '-'
            'nomor_ruangan': request.POST.get('nomor_ruangan') if request.POST.get('nomor_ruangan') != 'None' else '-',
            'layanan_antar': request.POST.get('layanan_antar') if request.POST.get('layanan_antar') != 'None' else '-',
            'alamat': request.POST.get('alamat') if request.POST.get('alamat') != 'None' else '-',
            
            # Boolean Penting untuk IF/ELSE di HTML
            'is_door_to_door': is_door_to_door
        }
        
        return render(request, 'main/booking_success.html', context)
    
    return redirect('home')