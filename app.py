
from flask import Flask, request, redirect, render_template_string, url_for
from pathlib import Path
from urllib.parse import quote
from datetime import datetime
import sqlite3

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

BASE = Path(__file__).resolve().parent
STATIC = BASE / "static"
MUSIC = STATIC / "music"
DB = BASE / "ucapan.db"

STATIC.mkdir(exist_ok=True)
MUSIC.mkdir(exist_ok=True)

# ==========================================
# PENGATURAN UNDANGAN
# ==========================================

NAMA_PRIA = "Muhammad Restian"
NAMA_WANITA = "Neng Wartinisa"

TANGGAL = "Minggu, 20 Juni 2027"
TANGGAL_ISO = "2027-06-20T08:00:00+07:00"

AKAD = "08.00 WIB"
RESEPSI = "11.00 WIB - selesai"

TEMPAT = "Nama Tempat Acara"
ALAMAT = "Silakan isi alamat lengkap acara"
MAPS = "https://maps.google.com/?q=Indonesia"

WA = "6281935184030"

FOTO = "foto_pasangan.jpg"
FOTO_PRIA = "restian.jpg"
FOTO_WANITA = "wartinisa.jpg"

GALERI = [
    "foto_pasangan.jpg",
    "restian.jpg",
    "wartinisa.jpg",
    "galeri1.jpg",
    "galeri2.jpg"
]

MUSIK_FILE = "music/backsound.mp3"

# ==========================================
# HADIAH DIGITAL / QRIS
# ==========================================

QRIS_FILE = "qris.png"

BANK = "Bank BCA"
NAMA_REKENING = "Muhammad Restian"
NOMOR_REKENING = "1234567890"

PESAN_HADIAH = (
    "Doa restu Anda merupakan hadiah terindah "
    "bagi perjalanan baru kami."
)

# ==========================================
# DATABASE
# ==========================================

def database():
    con = sqlite3.connect(DB, timeout=10)

    con.execute("""
        CREATE TABLE IF NOT EXISTS ucapan (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            pesan TEXT NOT NULL,
            hadir TEXT NOT NULL,
            waktu TEXT NOT NULL
        )
    """)

    con.commit()
    return con


def ambil_ucapan():
    con = database()

    data = con.execute("""
        SELECT nama, pesan, hadir, waktu
        FROM ucapan
        ORDER BY id DESC
        LIMIT 100
    """).fetchall()

    con.close()
    return data


# ==========================================
# TEMPLATE WEBSITE
# ==========================================

HTML = r"""
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#80634f">

<title>{{ pria }} & {{ wanita }} | Wedding</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Great+Vibes&family=Playfair+Display:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>

:root {
    --brown:#80634f;
    --dark:#493629;
    --cream:#f5eee5;
    --white:#fffaf5;
    --gold:#c5a477;
    --text:#655044;
    --pink:#d9b9aa;
}

* {
    box-sizing:border-box;
    margin:0;
    padding:0;
}

html {
    scroll-behavior:smooth;
    scroll-padding-top:80px;
}

body {
    background:var(--cream);
    color:var(--text);
    font-family:'DM Sans',sans-serif;
    overflow-x:hidden;
}

h1,h2,h3 {
    font-family:'Playfair Display',serif;
}

p {
    line-height:1.9;
}

.script {
    font-family:'Great Vibes',cursive;
}

.gold {
    color:var(--gold);
}

.eyebrow {
    font-size:11px;
    letter-spacing:5px;
    color:var(--gold);
    font-weight:bold;
}

section {
    padding:90px 20px;
    text-align:center;
}

.section-title {
    font-size:clamp(32px,7vw,46px);
    margin:18px 0;
}

.description {
    max-width:550px;
    margin:auto;
    font-size:14px;
}

.btn {
    display:inline-flex;
    justify-content:center;
    align-items:center;
    padding:13px 25px;
    margin:8px 4px;
    border:1px solid var(--gold);
    border-radius:40px;
    background:var(--gold);
    color:white;
    text-decoration:none;
    font-weight:bold;
    font-size:12px;
    cursor:pointer;
    transition:.4s;
}

.btn:hover {
    background:var(--dark);
    transform:translateY(-4px);
}

.btn-outline {
    background:transparent;
    color:var(--brown);
}

/* COVER */

.cover {
    position:fixed;
    inset:0;
    z-index:1000;
    display:flex;
    align-items:center;
    justify-content:center;
    padding:20px;
    color:white;
    text-align:center;
    background:
      linear-gradient(#49362955,#493629a8),
      url("{{ url_for('static',filename=foto) }}")
      center/cover no-repeat;
    transition:opacity 1.3s,visibility 1.3s;
}

.cover.hide {
    opacity:0;
    visibility:hidden;
    pointer-events:none;
}

.cover-card {
    width:100%;
    max-width:500px;
    padding:35px 20px;
    background:#49362945;
    backdrop-filter:blur(2px);
}

.cover-line {
    width:90%;
    height:1px;
    margin:15px auto;
    background:#fff9e9;
}

.cover h1 {
    font-size:clamp(38px,10vw,64px);
    font-weight:400;
    margin:20px 0;
}

.cover .eyebrow {
    color:white;
    letter-spacing:7px;
}

.guest {
    font-family:'Playfair Display',serif;
    font-size:23px;
    margin:15px 0;
}

/* NAVBAR */

nav {
    position:sticky;
    top:0;
    z-index:100;
    background:#fffaf5ed;
    backdrop-filter:blur(12px);
    padding:15px 5px;
    text-align:center;
    box-shadow:0 3px 15px #0000000a;
    overflow-x:auto;
    white-space:nowrap;
}

nav a {
    display:inline-block;
    margin:0 9px;
    color:var(--brown);
    text-decoration:none;
    font-size:10px;
    font-weight:bold;
    letter-spacing:1px;
    transition:.3s;
}

nav a:hover {
    color:var(--gold);
}

/* MUSIK */

.music {
    position:fixed;
    right:15px;
    top:85px;
    z-index:150;
    width:48px;
    height:48px;
    border-radius:50%;
    border:1px solid var(--gold);
    background:var(--brown);
    color:white;
    font-size:22px;
    cursor:pointer;
}

.music.playing {
    animation:pulse 2s infinite;
}

@keyframes pulse {
    50% {box-shadow:0 0 0 10px #c5a47740;}
}

/* HERO */

.hero {
    min-height:95vh;
    display:flex;
    justify-content:center;
    align-items:center;
    padding:50px 20px;
    color:white;
    background:
      linear-gradient(#49362975,#493629a8),
      url("{{ url_for('static',filename=foto) }}")
      center/cover fixed no-repeat;
}

.hero-content {
    max-width:650px;
}

.hero h1 {
    font-size:clamp(42px,10vw,75px);
    font-weight:400;
    line-height:1.3;
    margin:25px 0;
}

.hero .script {
    font-size:75px;
    color:#e9ceaa;
}

/* INTRO */

.intro {
    background:var(--white);
}

.bismillah {
    font-size:27px;
    margin-bottom:25px;
}

.flower {
    font-size:30px;
    color:var(--gold);
    margin:18px;
    animation:float 4s ease-in-out infinite;
}

@keyframes float {
    50% {transform:translateY(-12px) rotate(8deg);}
}

/* MEMPELAI */

.couple {
    background:#eee3d7;
}

.couple-grid {
    display:flex;
    justify-content:center;
    align-items:center;
    flex-wrap:wrap;
    gap:25px;
    margin-top:40px;
}

.person {
    width:270px;
    padding:28px 20px;
    border-radius:160px 160px 20px 20px;
    background:var(--white);
    box-shadow:0 12px 35px #49362912;
}

.foto-frame {
    width:160px;
    height:160px;
    margin:auto;
    padding:5px;
    border-radius:50%;
    background:linear-gradient(135deg,#c5a477,#fff0d4,#a47b4c);
}

.foto-mempelai {
    width:100%;
    height:100%;
    object-fit:cover;
    border-radius:50%;
}

.person h3 {
    margin:20px 0 10px;
    font-size:25px;
}

.ampersand {
    font-family:'Great Vibes',cursive;
    font-size:65px;
    color:var(--gold);
}

/* LOVE STORY */

.story {
    background:var(--white);
}

.timeline {
    max-width:520px;
    margin:40px auto 0;
    text-align:left;
    border-left:2px solid var(--gold);
    padding-left:25px;
}

.story-item {
    position:relative;
    margin-bottom:35px;
    padding:23px;
    border-radius:15px;
    background:#f5eee5;
}

.story-item:before {
    content:"♥";
    position:absolute;
    left:-36px;
    top:20px;
    color:var(--gold);
    font-size:20px;
}

.story-item h3 {
    margin-bottom:10px;
}

/* QUOTE */

.quote {
    background:var(--brown);
    color:white;
}

.ayat {
    max-width:600px;
    margin:auto;
    font-family:'Playfair Display',serif;
    font-size:21px;
    font-style:italic;
}

.translation {
    margin-top:20px;
    font-size:13px;
    color:#f1dfc8;
}

/* COUNTDOWN */

.event {
    background:var(--white);
}

.countdown {
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
    gap:12px;
    margin:35px 0;
}

.countdown div {
    min-width:75px;
    padding:17px 10px;
    border-radius:13px;
    background:var(--brown);
    color:white;
}

.countdown strong {
    display:block;
    font-size:28px;
    color:#f0d5ae;
}

.countdown span {
    font-size:10px;
}

.event-card {
    max-width:490px;
    margin:20px auto;
    padding:35px 20px;
    border:1px solid #dfc9a9;
    border-radius:20px;
    background:#fffaf5;
}

.event-card h3 {
    font-size:27px;
    margin:15px 0;
}

.event-divider {
    height:1px;
    width:70%;
    background:#ddc9ac;
    margin:25px auto;
}

/* GALERI */

.gallery {
    background:#eee3d7;
}

.gallery-grid {
    max-width:850px;
    margin:35px auto;
    display:grid;
    grid-template-columns:repeat(2,minmax(0,1fr));
    gap:15px;
}

.gallery-item {
    padding:8px;
    background:white;
    border-radius:14px;
    box-shadow:0 8px 25px #49362915;
    cursor:pointer;
    overflow:hidden;
}

.gallery-item img {
    width:100%;
    height:270px;
    object-fit:cover;
    border-radius:9px;
    transition:transform .8s;
}

.gallery-item:hover img {
    transform:scale(1.06);
}

/* LIGHTBOX */

.lightbox {
    display:none;
    position:fixed;
    inset:0;
    z-index:2000;
    align-items:center;
    justify-content:center;
    padding:20px;
    background:#17110eeF;
}

.lightbox.active {
    display:flex;
}

.lightbox img {
    max-width:95%;
    max-height:85vh;
    border-radius:12px;
}

.lightbox button {
    position:absolute;
    top:20px;
    right:25px;
    color:white;
    background:none;
    border:0;
    font-size:35px;
}

/* QRIS */

.gift {
    background:var(--white);
}

.gift-card {
    max-width:440px;
    margin:30px auto;
    padding:30px 20px;
    background:#f4ece1;
    border:1px solid #dec8a7;
    border-radius:20px;
}

.qris {
    width:100%;
    max-width:270px;
    display:block;
    margin:20px auto;
    padding:10px;
    border-radius:12px;
    background:white;
}

.bank-box {
    padding:18px;
    margin:20px 0;
    background:white;
    border-radius:12px;
    line-height:2;
}

.copy-btn {
    width:100%;
}

/* UCAPAN */

.rsvp {
    background:#eee3d7;
}

.form {
    max-width:480px;
    margin:30px auto;
    padding:25px;
    background:var(--white);
    text-align:left;
    border-radius:18px;
}

.form label {
    display:block;
    margin-top:12px;
    font-size:13px;
    font-weight:bold;
}

input,textarea,select {
    width:100%;
    display:block;
    padding:14px;
    margin:8px 0 15px;
    border:1px solid #dfd1c0;
    border-radius:10px;
    background:white;
    color:var(--text);
    font-family:inherit;
    font-size:14px;
}

.form button {
    width:100%;
}

.success,.error {
    max-width:480px;
    padding:13px;
    margin:20px auto;
    border-radius:10px;
}

.success {
    background:#e2efdf;
    color:#345b38;
}

.error {
    background:#f8dddd;
    color:#9c3030;
}

.wish {
    max-width:480px;
    margin:14px auto;
    padding:20px;
    text-align:left;
    background:white;
    border-left:4px solid var(--gold);
    border-radius:8px;
}

.wish-name {
    font-weight:bold;
    color:var(--brown);
}

.wish-status {
    display:inline-block;
    padding:5px 10px;
    margin:8px 0;
    border-radius:20px;
    background:#eee3d7;
    font-size:11px;
}

/* CLOSING */

.closing {
    background:var(--brown);
    color:white;
}

.closing h2 {
    font-size:clamp(40px,9vw,65px);
    margin:25px 0;
}

.closing .script {
    color:#edcfaa;
}

footer {
    padding:30px 15px;
    text-align:center;
    color:#eee0cf;
    background:var(--dark);
    font-size:13px;
}

/* WHATSAPP */

.wa {
    position:fixed;
    bottom:18px;
    right:15px;
    z-index:150;
    padding:13px 18px;
    border-radius:40px;
    color:white;
    background:#20b45a;
    text-decoration:none;
    font-weight:bold;
    font-size:12px;
}

/* FADE IN OUT SCROLL */

.reveal {
    opacity:0;
    transform:translateY(45px);
    filter:blur(5px);
    transition:
        opacity 1s ease,
        transform 1s ease,
        filter 1s ease;
}

.reveal.show {
    opacity:1;
    transform:translateY(0);
    filter:blur(0);
}

/* FOTO MENGAMBANG */

.float-photo {
    animation:photoFloat 5s ease-in-out infinite;
}

@keyframes photoFloat {
    0%,100% {
        transform:translateY(0);
    }
    50% {
        transform:translateY(-12px);
    }
}

/* KELopak */

.petal {
    position:fixed;
    top:-30px;
    z-index:5;
    pointer-events:none;
    animation:fall linear forwards;
}

@keyframes fall {
    to {
        transform:translateY(110vh) rotate(500deg);
        opacity:0;
    }
}

/* RESPONSIVE */

@media(max-width:550px) {

    section {
        padding:70px 16px;
    }

    nav a {
        margin:0 6px;
        font-size:9px;
    }

    .person {
        width:100%;
        max-width:290px;
    }

    .gallery-grid {
        gap:9px;
    }

    .gallery-item img {
        height:190px;
    }

    .countdown div {
        min-width:65px;
    }

    .form {
        padding:20px 16px;
    }

    .hero {
        background-attachment:scroll;
    }
}

@media(prefers-reduced-motion:reduce) {
    *,*::before,*::after {
        animation:none !important;
        transition:none !important;
        scroll-behavior:auto !important;
    }
}

</style>
</head>

<body>

<!-- COVER -->

<div class="cover" id="cover">

    <div class="cover-card">

        <p class="eyebrow">THE WEDDING OF</p>

        <div class="cover-line"></div>

        <h1>
            {{ pria }}<br>
            <span class="script gold">&</span><br>
            {{ wanita }}
        </h1>

        <div class="cover-line"></div>

        <p>{{ tanggal }}</p>

        <br>

        <p>Kepada Yth.</p>

        <div class="guest">
            {{ tamu }}
        </div>

        <p style="font-size:12px">
            Mohon maaf apabila ada kesalahan
            penulisan nama atau gelar.
        </p>

        <button class="btn" onclick="bukaUndangan()">
            ♡ BUKA UNDANGAN
        </button>

    </div>

</div>

<!-- MUSIK -->

<audio id="musik" loop preload="none">
    <source src="{{ url_for('static',filename=musik_file) }}"
    type="audio/mpeg">
</audio>

<button class="music" id="musicBtn" onclick="musikToggle()">♫</button>

<!-- NAVIGASI -->

<nav>
    <a href="#home">HOME</a>
    <a href="#mempelai">MEMPELAI</a>
    <a href="#story">LOVE STORY</a>
    <a href="#acara">ACARA</a>
    <a href="#galeri">GALERI</a>
    <a href="#gift">GIFT</a>
    <a href="#ucapan">UCAPAN</a>
</nav>

<!-- HERO -->

<section class="hero" id="home">

    <div class="hero-content reveal">

        <p class="eyebrow" style="color:white">
            THE WEDDING CELEBRATION
        </p>

        <h1>
            {{ pria }}<br>
            <span class="script">&</span><br>
            {{ wanita }}
        </h1>

        <p>
            Dua hati, satu cinta, satu tujuan,
            dan perjalanan baru untuk selamanya.
        </p>

        <p style="margin:25px">
            {{ tanggal }}
        </p>

        <a href="#acara" class="btn">
            LIHAT DETAIL ACARA ↓
        </a>

    </div>

</section>

<!-- PEMBUKAAN -->

<section class="intro reveal">

    <p class="bismillah">
        بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيم
    </p>

    <p class="eyebrow">A SPECIAL MOMENT</p>

    <h2 class="section-title">
        Assalamu'alaikum
    </h2>

    <p class="description">
        Dengan memohon rahmat dan ridho Allah SWT,
        kami bermaksud menyelenggarakan pernikahan
        dan mengundang Bapak/Ibu/Saudara/i untuk
        hadir serta memberikan doa restu.
    </p>

    <div class="flower">❀</div>

</section>

<!-- MEMPELAI -->

<section class="couple" id="mempelai">

    <div class="reveal">

        <p class="eyebrow">THE BRIDE & GROOM</p>

        <h2 class="section-title">Kedua Mempelai</h2>

        <p class="description">
            Dua insan yang dipertemukan dalam
            sebuah cerita indah bernama cinta.
        </p>

    </div>

    <div class="couple-grid">

        <div class="person reveal float-photo">

            <div class="foto-frame">
                <img class="foto-mempelai"
                src="{{ url_for('static',filename=foto_pria) }}"
                alt="Foto mempelai pria">
            </div>

            <h3>{{ pria }}</h3>

            <p>Putra dari</p>
            <p><b>Bapak & Ibu</b></p>

        </div>

        <div class="ampersand reveal">&</div>

        <div class="person reveal float-photo">

            <div class="foto-frame">
                <img class="foto-mempelai"
                src="{{ url_for('static',filename=foto_wanita) }}"
                alt="Foto mempelai wanita">
            </div>

            <h3>{{ wanita }}</h3>

            <p>Putri dari</p>
            <p><b>Bapak & Ibu</b></p>

        </div>

    </div>

</section>

<!-- LOVE STORY -->

<section class="story" id="story">

    <div class="reveal">

        <p class="eyebrow">OUR JOURNEY</p>

        <h2 class="section-title">Love Story</h2>

        <p class="description">
            Setiap kisah memiliki awal.
            Inilah perjalanan dua hati menuju satu tujuan.
        </p>

    </div>

    <div class="timeline">

        <div class="story-item reveal">
            <h3>♡ Awal Pertemuan</h3>
            <p>
                Semua berawal dari sebuah pertemuan
                sederhana yang menjadi awal cerita kami.
            </p>
        </div>

        <div class="story-item reveal">
            <h3>♡ Menjalin Kisah</h3>
            <p>
                Waktu mengajarkan kami untuk saling
                mengenal, memahami, dan menjaga.
            </p>
        </div>

        <div class="story-item reveal">
            <h3>♡ Hari Bahagia</h3>
            <p>
                Dengan restu keluarga, kami memutuskan
                melangkah bersama dalam ikatan pernikahan.
            </p>
        </div>

    </div>

</section>

<!-- AYAT -->

<section class="quote reveal">

    <p class="eyebrow">A PROMISE OF LOVE</p>

    <h2 class="section-title">QS. Ar-Rum: 21</h2>

    <p class="ayat">
        "Dan di antara tanda-tanda kekuasaan-Nya
        ialah Dia menciptakan untukmu pasangan hidup
        dari jenismu sendiri, supaya kamu merasa
        tenteram di sampingnya."
    </p>

    <p class="translation">
        Semoga Allah menjadikan pernikahan ini
        penuh sakinah, mawaddah, dan rahmah.
    </p>

</section>

<!-- COUNTDOWN DAN ACARA -->

<section class="event" id="acara">

    <div class="reveal">

        <p class="eyebrow">SAVE THE DATE</p>

        <h2 class="section-title">Hari Bahagia Kami</h2>

        <p class="description">
            Catat tanggalnya dan mari rayakan
            momen istimewa bersama kami.
        </p>

    </div>

    <div class="countdown reveal" id="countdown"
         data-date="{{ tanggal_iso }}">

        <div>
            <strong id="hari">00</strong>
            <span>HARI</span>
        </div>

        <div>
            <strong id="jam">00</strong>
            <span>JAM</span>
        </div>

        <div>
            <strong id="menit">00</strong>
            <span>MENIT</span>
        </div>

        <div>
            <strong id="detik">00</strong>
            <span>DETIK</span>
        </div>

    </div>

    <div class="event-card reveal">

        <div class="flower">💍</div>

        <p class="eyebrow">WEDDING CEREMONY</p>

        <h3>Akad Nikah</h3>

        <p>{{ tanggal }}</p>
        <b>{{ akad }}</b>

        <div class="event-divider"></div>

        <div class="flower">🌷</div>

        <p class="eyebrow">WEDDING RECEPTION</p>

        <h3>Resepsi</h3>

        <p>{{ tanggal }}</p>
        <b>{{ resepsi }}</b>

        <div class="event-divider"></div>

        <p class="eyebrow">WEDDING VENUE</p>

        <h3>{{ tempat }}</h3>

        <p>{{ alamat }}</p>

        <a href="{{ maps }}" target="_blank"
           rel="noopener" class="btn">
            📍 BUKA GOOGLE MAPS
        </a>

    </div>

</section>

<!-- GALERI -->

<section class="gallery" id="galeri">

    <div class="reveal">

        <p class="eyebrow">OUR SWEET MOMENTS</p>

        <h2 class="section-title">Galeri Cinta</h2>

        <p class="description">
            Potongan kenangan yang akan selalu
            menjadi bagian dari cerita kami.
        </p>

    </div>

    <div class="gallery-grid">

        {% for gambar in galeri %}

        <div class="gallery-item reveal"
             onclick="bukaFoto('{{ url_for('static',filename=gambar) }}')">

            <img class="float-photo"
                 src="{{ url_for('static',filename=gambar) }}"
                 alt="Galeri pernikahan"
                 loading="lazy"
                 onerror="this.parentElement.style.display='none'">

        </div>

        {% endfor %}

    </div>

</section>

<!-- LIGHTBOX -->

<div class="lightbox" id="lightbox"
     onclick="tutupFoto()">

    <button onclick="tutupFoto()">×</button>

    <img id="fotoBesar" src="" alt="Foto besar">

</div>

<!-- HADIAH DIGITAL QRIS -->

<section class="gift" id="gift">

    <div class="reveal">

        <p class="eyebrow">WEDDING GIFT</p>

        <h2 class="section-title">Kirim Hadiah</h2>

        <p class="description">
            {{ pesan_hadiah }}
            Bagi keluarga dan sahabat yang ingin
            memberikan tanda kasih, dapat melalui:
        </p>

    </div>

    <div class="gift-card reveal">

        <div class="flower">♡</div>

        <h3>Scan QRIS</h3>

        <p style="font-size:12px">
            Scan menggunakan aplikasi pembayaran
            yang mendukung QRIS.
        </p>

        <img class="qris"
             src="{{ url_for('static',filename=qris_file) }}"
             alt="QRIS Wedding"
             onerror="this.style.display='none';document.getElementById('qrisError').style.display='block'">

        <p id="qrisError"
           style="display:none;color:#a33;font-size:12px">
            File QRIS belum dipasang.
        </p>

        <a href="{{ url_for('static',filename=qris_file) }}"
           download="QRIS-Wedding.png"
           class="btn">
            SIMPAN QRIS
        </a>

        <div class="event-divider"></div>

        <h3>Transfer Bank</h3>

        <div class="bank-box">

            <b>{{ bank }}</b>

            <p>{{ nama_rekening }}</p>

            <h2 id="nomorRekening">{{ rekening }}</h2>

        </div>

        <button class="btn copy-btn"
                onclick="salinRekening()">
            SALIN NOMOR REKENING
        </button>

    </div>

</section>

<!-- RSVP -->

<section class="rsvp" id="ucapan">

    <div class="reveal">

        <p class="eyebrow">WISHES & RSVP</p>

        <h2 class="section-title">Ucapan & Doa</h2>

        <p class="description">
            Kehadiran dan doa Anda merupakan
            kebahagiaan yang sangat berarti bagi kami.
        </p>

    </div>

    {% if sukses %}

    <div class="success">
        ✓ Ucapan berhasil dikirim. Terima kasih!
    </div>

    {% endif %}

    {% if error %}

    <div class="error">{{ error }}</div>

    {% endif %}

    <form class="form" method="POST" action="/kirim">

        <label>Nama Lengkap</label>

        <input type="text" name="nama"
               maxlength="80"
               placeholder="Masukkan nama Anda"
               required>

        <label>Konfirmasi Kehadiran</label>

        <select name="hadir" required>
            <option value="Hadir">Insya Allah Hadir</option>
            <option value="Tidak hadir">Mohon maaf, tidak hadir</option>
            <option value="Masih ragu">Masih belum pasti</option>
        </select>

        <label>Ucapan dan Doa</label>

        <textarea name="pesan" rows="4"
                  maxlength="1000"
                  placeholder="Tuliskan doa terbaik..."
                  required></textarea>

        <button class="btn" type="submit">
            KIRIM UCAPAN ♥
        </button>

    </form>

    <h3 class="reveal" style="margin:40px 0 20px">
        Doa dari Para Tamu
    </h3>

    {% if ucapan %}

        {% for u in ucapan %}

        <div class="wish reveal">

            <div class="wish-name">{{ u[0] }}</div>

            <span class="wish-status">{{ u[2] }}</span>

            <p>{{ u[1] }}</p>

            <small>{{ u[3] }}</small>

        </div>

        {% endfor %}

    {% else %}

        <p>Belum ada ucapan. Jadilah yang pertama.</p>

    {% endif %}

</section>

<!-- PENUTUP -->

<section class="closing reveal">

    <p class="eyebrow">THANK YOU</p>

    <div class="flower">❀</div>

    <h2>
        {{ pria }}<br>
        <span class="script">&</span><br>
        {{ wanita }}
    </h2>

    <p class="description">
        Merupakan suatu kehormatan dan kebahagiaan
        bagi kami apabila Bapak/Ibu/Saudara/i
        berkenan hadir dan memberikan doa restu.
    </p>

    <br>

    <p>Terima kasih atas segala doa dan kasih sayang.</p>

    <a class="btn" href="https://wa.me/{{ wa }}"
       target="_blank" rel="noopener">
        HUBUNGI KAMI
    </a>

    <button class="btn btn-outline"
            onclick="bagikanUndangan()">
        BAGIKAN UNDANGAN
    </button>

</section>

<footer>

    <p>Made with love ♥</p>

    <p>{{ pria }} & {{ wanita }}</p>

    <small>Wedding Invitation 2027</small>

</footer>

<a class="wa"
   href="https://wa.me/{{ wa }}?text={{ pesan_wa }}"
   target="_blank" rel="noopener">
   ☎ WhatsApp
</a>

<!-- JAVASCRIPT -->

<script>

// BUKA UNDANGAN

function bukaUndangan() {

    document.getElementById("cover").classList.add("hide");

    const audio = document.getElementById("musik");

    audio.play().then(() => {
        document.getElementById("musicBtn").classList.add("playing");
    }).catch(() => {
        alert("Musik belum tersedia atau gagal diputar.");
    });

}

// MUSIK

function musikToggle() {

    const audio = document.getElementById("musik");
    const btn = document.getElementById("musicBtn");

    if (audio.paused) {

        audio.play().then(() => {
            btn.innerHTML = "♫";
            btn.classList.add("playing");
        }).catch(() => {
            alert("Periksa file musik.");
        });

    } else {

        audio.pause();
        btn.innerHTML = "♪";
        btn.classList.remove("playing");

    }

}

// FADE IN DAN FADE OUT BERULANG SAAT SCROLL

const observer = new IntersectionObserver(entries => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {
            entry.target.classList.add("show");
        } else {
            entry.target.classList.remove("show");
        }

    });

}, {
    threshold:0.15,
    rootMargin:"0px 0px -30px 0px"
});

document.querySelectorAll(".reveal").forEach(element => {
    observer.observe(element);
});

// COUNTDOWN

function hitungMundur() {

    const el = document.getElementById("countdown");

    const target = new Date(el.dataset.date).getTime();

    const selisih = target - Date.now();

    if (isNaN(target)) return;

    if (selisih <= 0) {
        el.innerHTML = "<h3>Hari Bahagia Telah Tiba! ♥</h3>";
        return;
    }

    const hari = Math.floor(selisih / 86400000);

    const jam = Math.floor(
        (selisih % 86400000) / 3600000
    );

    const menit = Math.floor(
        (selisih % 3600000) / 60000
    );

    const detik = Math.floor(
        (selisih % 60000) / 1000
    );

    document.getElementById("hari").textContent = hari;

    document.getElementById("jam").textContent =
        String(jam).padStart(2,"0");

    document.getElementById("menit").textContent =
        String(menit).padStart(2,"0");

    document.getElementById("detik").textContent =
        String(detik).padStart(2,"0");

}

hitungMundur();
setInterval(hitungMundur,1000);

// LIGHTBOX FOTO

function bukaFoto(src) {

    document.getElementById("fotoBesar").src = src;

    document.getElementById("lightbox").classList.add("active");

}

function tutupFoto() {

    document.getElementById("lightbox").classList.remove("active");

}

// SALIN REKENING

function salinRekening() {

    const nomor = document.getElementById("nomorRekening").textContent;

    if (navigator.clipboard && window.isSecureContext) {

        navigator.clipboard.writeText(nomor).then(() => {
            alert("Nomor rekening berhasil disalin.");
        });

    } else {

        const input = document.createElement("textarea");
        input.value = nomor;
        document.body.appendChild(input);
        input.select();
        document.execCommand("copy");
        input.remove();

        alert("Nomor rekening berhasil disalin.");

    }

}

// KELopak BUNGA

function buatKelopak() {

    const petal = document.createElement("div");

    petal.className = "petal";

    petal.textContent = ["✿","❀","♥","♡"][
        Math.floor(Math.random()*4)
    ];

    petal.style.left = Math.random()*100+"vw";

    petal.style.fontSize = (12+Math.random()*15)+"px";

    petal.style.color = ["#d9b9aa","#c5a477","#f1d9d3"][
        Math.floor(Math.random()*3)
    ];

    petal.style.animationDuration = (8+Math.random()*7)+"s";

    document.body.appendChild(petal);

    setTimeout(() => petal.remove(),16000);

}

setInterval(buatKelopak,2200);

// BAGIKAN UNDANGAN

async function bagikanUndangan() {

    const data = {
        title:"Undangan Pernikahan",
        text:"Kami mengundang Anda ke pernikahan {{ pria }} & {{ wanita }}.",
        url:window.location.href
    };

    if (navigator.share) {

        try {
            await navigator.share(data);
        } catch(error) {}

    } else {

        try {

            await navigator.clipboard.writeText(window.location.href);

            alert("Link undangan berhasil disalin.");

        } catch(error) {

            prompt("Salin link undangan:",window.location.href);

        }

    }

}

// NAVIGASI OTOMATIS MENUTUP COVER

document.querySelectorAll("nav a").forEach(link => {

    link.addEventListener("click",() => {

        document.getElementById("cover").classList.add("hide");

    });

});

</script>

</body>
</html>
"""


# ==========================================
# HALAMAN UTAMA
# ==========================================

@app.route("/")
def home():

    tamu = request.args.get("to","Tamu Undangan").strip()

    if not tamu:
        tamu = "Tamu Undangan"

    tamu = tamu[:100]

    return render_template_string(
        HTML,

        pria=NAMA_PRIA,
        wanita=NAMA_WANITA,
        tamu=tamu,

        tanggal=TANGGAL,
        tanggal_iso=TANGGAL_ISO,

        akad=AKAD,
        resepsi=RESEPSI,

        tempat=TEMPAT,
        alamat=ALAMAT,
        maps=MAPS,

        wa=WA,

        foto=FOTO,
        foto_pria=FOTO_PRIA,
        foto_wanita=FOTO_WANITA,
        galeri=GALERI,

        musik_file=MUSIK_FILE,

        qris_file=QRIS_FILE,
        bank=BANK,
        nama_rekening=NAMA_REKENING,
        rekening=NOMOR_REKENING,
        pesan_hadiah=PESAN_HADIAH,

        pesan_wa=quote(
            "Assalamu'alaikum, saya ingin menghubungi "
            "Muhammad Restian dan Neng Wartinisa."
        ),

        ucapan=ambil_ucapan(),

        sukses=request.args.get("sukses") == "1",
        error=request.args.get("error","")
    )


# ==========================================
# SIMPAN UCAPAN
# ==========================================

@app.route("/kirim", methods=["POST"])
def kirim():

    nama = request.form.get("nama","").strip()

    pesan = request.form.get("pesan","").strip()

    hadir = request.form.get("hadir","").strip()

    if not nama or not pesan:

        return redirect(
            "/?error=Nama%20dan%20ucapan%20wajib%20diisi#ucapan"
        )

    if len(nama) > 80 or len(pesan) > 1000:

        return redirect(
            "/?error=Pesan%20terlalu%20panjang#ucapan"
        )

    if hadir not in ["Hadir","Tidak hadir","Masih ragu"]:

        return redirect(
            "/?error=Pilihan%20kehadiran%20tidak%20valid#ucapan"
        )

    waktu = datetime.now().strftime("%d-%m-%Y %H:%M")

    con = database()

    try:

        con.execute("""
            INSERT INTO ucapan (nama,pesan,hadir,waktu)
            VALUES (?,?,?,?)
        """,(nama,pesan,hadir,waktu))

        con.commit()

    finally:

        con.close()

    return redirect("/?sukses=1#ucapan")


# ==========================================
# JALANKAN SERVER
# ==========================================

if __name__ == "__main__":

    con = database()
    con.close()

    print("======================================")
    print("       WEDDING INVITATION")
    print("       MUHAMMAD RESTIAN")
    print("       & NENG WARTINISA")
    print("======================================")
    print("Website: http://127.0.0.1:5000")
    print("======================================")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )
