import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="6 bulan · sayang", page_icon="🩶", layout="centered")

html_code = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover, user-scalable=no">
    <title>6 bulan · sayang</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300;14..32,400;14..32,500;14..32,600;14..32,700&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Inter', sans-serif; background: #2c0e0e; overflow-x: hidden; }
        .screen {
            min-height: 100vh;
            width: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 2rem;
            position: relative;
        }
        .code-screen { background: #2c0e0e; }
        .code-box {
            background: rgba(255, 242, 235, 0.1);
            backdrop-filter: blur(8px);
            border-radius: 2rem;
            padding: 2rem;
            width: 90%;
            max-width: 340px;
            text-align: center;
            border: 1px solid rgba(200, 180, 170, 0.3);
        }
        .code-box h2 {
            color: #ecd2bf;
            font-weight: 500;
            margin-bottom: 10px;
        }
        .code-box input {
            width: 100%;
            padding: 14px;
            font-size: 1.5rem;
            text-align: center;
            letter-spacing: 4px;
            background: #fef6f0;
            border: none;
            border-radius: 60px;
            font-weight: 600;
            color: #2c0e0e;
            margin: 1.5rem 0;
            outline: none;
        }
        button {
            background: #a1442b;
            border: none;
            padding: 12px 28px;
            border-radius: 40px;
            font-size: 1rem;
            font-weight: 600;
            color: white;
            cursor: pointer;
            transition: 0.2s;
        }
        button:active { transform: scale(0.96); }
        .hidden { display: none; }
        .love-transition {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: #2c0e0e;
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 200;
            transition: opacity 0.7s ease;
            pointer-events: none;
        }
        .floating-heart {
            font-size: 5rem;
            color: #aaa7a4;
            animation: pulseHeart 1.1s ease infinite;
        }
        @keyframes pulseHeart {
            0% { transform: scale(0.7); opacity: 0.5; }
            100% { transform: scale(1.3); opacity: 0; }
        }
        .anniversary-screen { background: #2c0e0e; text-align: center; }
        .anniversary-title h1 {
            font-size: 1.6rem;
            font-weight: 400;
            letter-spacing: 1px;
            color: #f5e2d3;
            margin-bottom: 1rem;
        }
        .big-six {
            font-size: 10rem;
            font-weight: 800;
            color: #e4b363;
            text-shadow: 0 0 12px #d4a259;
            line-height: 1;
            margin: 0.25rem 0;
        }
        .month-text {
            font-size: 1.3rem;
            font-weight: 400;
            color: #eedbcb;
            margin-top: 0.5rem;
        }
        .next-btn { margin-top: 2.5rem; background: #a1442b; padding: 12px 32px; }
        .menu-screen { justify-content: center; gap: 1rem; }
        .menu-card {
            background: rgba(44, 14, 14, 0.7);
            backdrop-filter: blur(4px);
            width: 90%;
            max-width: 320px;
            border-radius: 2rem;
            padding: 1.2rem;
            text-align: center;
            border: 1px solid #aa6b53;
            margin: 0.5rem 0;
            cursor: pointer;
            transition: 0.2s;
        }
        .menu-card:active { transform: scale(0.97); background: #3e1e1e; }
        .menu-card span { font-size: 1.4rem; font-weight: 500; color: #ecd6c4; }
        .back-home {
            position: fixed;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            background: #2c1a14cc;
            backdrop-filter: blur(8px);
            padding: 8px 24px;
            border-radius: 40px;
            font-size: 0.8rem;
            color: #c7aa99;
            border: none;
            width: auto;
            z-index: 30;
        }
        .content-panel {
            width: 90%;
            max-width: 380px;
            background: rgba(0,0,0,0.2);
            border-radius: 2rem;
            padding: 1.8rem;
            text-align: left;
            color: #f2e0d4;
            font-size: 0.96rem;
            line-height: 1.55;
            max-height: 75vh;
            overflow-y: auto;
        }
        .content-panel p { margin-bottom: 1rem; }
        .love-animation-screen { background: black; padding: 0; }
        .stars-screen { background: radial-gradient(circle at 10% 30%, #0a1930, #020814); }
        .stars-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 1.2rem;
            max-width: 320px;
            margin: 1rem auto;
        }
        .star-btn {
            background: #f9e0a8;
            width: 70px;
            height: 70px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2rem;
            box-shadow: 0 0 12px #ffd27a;
            cursor: pointer;
            background: #f7d98c;
            color: #5f2a1a;
        }
        .star-btn:active { transform: scale(0.9); background: #ffe2a3; }
        .hidden-star { background: #c7aa7e; box-shadow: 0 0 8px #ad8a62; }
        .star-message {
            background: #181818cc;
            backdrop-filter: blur(10px);
            border-radius: 2rem;
            padding: 1rem;
            margin-top: 1rem;
            font-size: 0.9rem;
            text-align: center;
            color: #f5dbc8;
        }
        .close-icon {
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: #392019;
            border-radius: 2rem;
            padding: 6px 18px;
            font-size: 0.7rem;
            color: #dbb59b;
            border: none;
        }
        canvas { display: block; margin: auto; }
        .note {
            font-size: 0.7rem;
            text-align: center;
            margin-top: 1rem;
            color: #c7aa99;
        }
    </style>
</head>
<body>

<!-- SCREEN 1 : KODE -->
<div id="screenCode" class="screen code-screen">
    <div class="code-box">
        <h2>enter the code</h2>
        <input type="number" id="codeInput" placeholder="6182" inputmode="numeric">
        <button id="submitCodeBtn">→ unlock</button>
    </div>
</div>

<!-- TRANSISI LOVE ABU -->
<div id="loveTransition" class="love-transition hidden">
    <div class="floating-heart">🩶</div>
</div>

<!-- SCREEN 2 : HAPPY ANNIVERSARY + 6 -->
<div id="screenAnniversary" class="screen anniversary-screen hidden">
    <div class="anniversary-title">
        <h1>Happy 6 Month Anniversary</h1>
        <div class="big-six">6</div>
        <div class="month-text"></div>
        <button id="nextToMenuBtn" class="next-btn">Next</button>
    </div>
</div>

<!-- SCREEN 3 : MENU -->
<div id="screenMenu" class="screen hidden" style="background: #2c0e0e; justify-content: center;">
    <div class="menu-card" data-opt="month6"><span>6 Month</span></div>
    <div class="menu-card" data-opt="love"><span>Love</span></div>
    <div class="menu-card" data-opt="stars"><span>Stars</span></div>
    <button id="resetFromMenu" class="back-home" style="position: relative; margin-top: 40px;">⌂ home</button>
</div>

<!-- OPSI 6 MONTH : kata-katamu -->
<div id="month6Content" class="screen hidden" style="background: #2c0e0e; justify-content: center;">
    <div class="content-panel">
        <p>Sebenernya aku sampai sekarang masih agak ga percaya kita udah enam bulan.<br>
        Aku ga tahu sih, mungkin karena dulu enam bulan itu kelihatannya jauh banget. Bahkan aku pernah mikir, "masa iya bisa sampai selama itu?"<br>
        Makanya aku pengen ngerayain hari ini.<br>
        Bukan karena enam bulan itu angka yang luar biasa besar. Tapi karena buat aku pribadi, ini adalah sesuatu yang dulu rasanya cukup mustahil buat dibayangin.<br>
        Pokoknya, aku cuma mau bilang kalau aku seneng pernah sampai di titik ini sama kamu.<br>
        Mungkin kamu juga heran kenapa aku begitu semangat ngerayain enam bulan ini.<br>
        Soalnya kita ga pernah benar-benar tahu apa yang bakal terjadi ke depannya. Karena itu, aku ga mau nunggu momen yang lebih besar buat bersyukur atas apa yang kita punya sekarang.<br>
        Sebenernya aku pernah kepikiran buat ngerayain pas satu tahun nanti. Tapi daripada sibuk mikirin sesuatu yang belum tentu terjadi ya kan? aku lebih memilih merayakan apa yang udah berhasil kita lewati hari ini.<br>
        Jadi, Happy 6 month anniversary, sayang 🩶</p>
        <div class="note">💬 nanti kamu bisa balas lewat chat aja ya, sayang.</div>
        <button id="backFromMonth" class="back-home" style="margin-top: 20px;">← kembali</button>
    </div>
</div>

<!-- OPSI LOVE ANIMATION -->
<div id="loveCanvasScreen" class="screen hidden love-animation-screen" style="background: black; padding: 0;">
    <canvas id="loveCanvas" width="350" height="600" style="width: 100%; height: auto; background: black; max-width: 400px; margin: auto;"></canvas>
    <button id="closeLoveBtn" class="close-icon">tutup</button>
</div>

<!-- OPSI STARS -->
<div id="starsScreen" class="screen hidden stars-screen">
    <div style="text-align: center;">
        <div class="stars-container" id="starsContainer"></div>
        <div id="starMsgArea" class="star-message hidden"></div>
        <button id="backFromStars" class="back-home" style="position: relative; margin-top: 20px;">← kembali</button>
    </div>
</div>

<script>
    (function(){
        const validCode = "6182";
        const screenCode = document.getElementById('screenCode');
        const screenAnn = document.getElementById('screenAnniversary');
        const screenMenu = document.getElementById('screenMenu');
        const month6Div = document.getElementById('month6Content');
        const loveCanvasDiv = document.getElementById('loveCanvasScreen');
        const starsDiv = document.getElementById('starsScreen');
        const loveTransitionDiv = document.getElementById('loveTransition');

        function transitionLove(callback) {
            loveTransitionDiv.classList.remove('hidden');
            setTimeout(() => {
                loveTransitionDiv.classList.add('hidden');
                if(callback) callback();
            }, 700);
        }

        document.getElementById('submitCodeBtn').addEventListener('click', () => {
            const val = document.getElementById('codeInput').value.trim();
            if(val === validCode) {
                transitionLove(() => {
                    screenCode.classList.add('hidden');
                    screenAnn.classList.remove('hidden');
                });
            } else { alert("kode salah, coba 6182"); }
        });

        document.getElementById('nextToMenuBtn').addEventListener('click', () => {
            transitionLove(() => {
                screenAnn.classList.add('hidden');
                screenMenu.classList.remove('hidden');
            });
        });

        document.querySelector('[data-opt="month6"]').addEventListener('click', () => {
            screenMenu.classList.add('hidden');
            month6Div.classList.remove('hidden');
        });
        document.getElementById('backFromMonth').addEventListener('click', () => {
            month6Div.classList.add('hidden');
            screenMenu.classList.remove('hidden');
        });

        let loveAnimId = null;
        function initLoveCanvas() {
            const canvas = document.getElementById('loveCanvas');
            const ctx = canvas.getContext('2d');
            const w = canvas.width = Math.min(window.innerWidth, 400);
            const h = canvas.height = 600;
            ctx.fillStyle = "#000000";
            ctx.fillRect(0,0,w,h);
            const total = 240;
            const heartPositions = [];
            for(let i = 0; i < total; i++) {
                let t = i * Math.PI * 2 / total;
                let x = 16 * Math.pow(Math.sin(t),3);
                let y = 13 * Math.cos(t) - 5 * Math.cos(2*t) - 2*Math.cos(3*t) - Math.cos(4*t);
                let px = w/2 + x * 11;
                let py = h/2 - y * 9.5;
                heartPositions.push({x: px, y: py});
            }
            const particles = [];
            for(let i=0;i<total;i++) {
                let base = heartPositions[i % heartPositions.length];
                particles.push({
                    x: base.x, y: base.y, baseX: base.x, baseY: base.y,
                    offset: Math.random() * Math.PI * 2,
                    speed: 0.005 + Math.random() * 0.012,
                    amp: 1.8 + Math.random() * 4.2,
                    text: "I love you"
                });
            }
            let time = 0;
            function draw() {
                if(!ctx) return;
                ctx.fillStyle = "#000000";
                ctx.fillRect(0,0,w,h);
                ctx.font = "bold 12px 'Inter', system-ui";
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";
                for(let p of particles) {
                    let dx = Math.sin(time * p.speed + p.offset) * p.amp;
                    let dy = Math.cos(time * 0.7 + p.offset) * p.amp;
                    let x = p.baseX + dx;
                    let y = p.baseY + dy;
                    ctx.fillStyle = "#a1442b";
                    ctx.fillText(p.text, x, y);
                }
                time += 0.028;
                loveAnimId = requestAnimationFrame(draw);
            }
            draw();
        }
        function stopLoveCanvas() { if(loveAnimId){ cancelAnimationFrame(loveAnimId); loveAnimId=null; } }
        document.querySelector('[data-opt="love"]').addEventListener('click', () => {
            screenMenu.classList.add('hidden');
            loveCanvasDiv.classList.remove('hidden');
            setTimeout(() => initLoveCanvas(), 50);
        });
        document.getElementById('closeLoveBtn').addEventListener('click', () => {
            stopLoveCanvas();
            loveCanvasDiv.classList.add('hidden');
            screenMenu.classList.remove('hidden');
        });

        const starsData = [
            { id:0, msg:"6 month with you 🩶" }, { id:1, msg:"I'm lucky to meet you" },
            { id:2, msg:"A reason to smile" }, { id:3, msg:"I love you so much" },
            { id:4, msg:"Still choosing you" }, { id:5, msg:"One of my best decisions" }
        ];
        let hiddenStarClicked = false;
        function buildStars() {
            const container = document.getElementById('starsContainer');
            container.innerHTML = '';
            for(let i=0;i<starsData.length;i++) {
                const starDiv = document.createElement('div');
                starDiv.className = 'star-btn';
                starDiv.innerHTML = '⭐';
                starDiv.setAttribute('data-idx', i);
                starDiv.addEventListener('click', (e) => {
                    const idx = parseInt(starDiv.getAttribute('data-idx'));
                    const msgDiv = document.getElementById('starMsgArea');
                    msgDiv.classList.remove('hidden');
                    msgDiv.innerHTML = starsData[idx].msg;
                    setTimeout(() => msgDiv.classList.add('hidden'), 2000);
                });
                container.appendChild(starDiv);
            }
            const hiddenStar = document.createElement('div');
            hiddenStar.className = 'star-btn hidden-star';
            hiddenStar.innerHTML = '🌙';
            hiddenStar.addEventListener('click', () => {
                if(!hiddenStarClicked) {
                    hiddenStarClicked = true;
                    const msgDiv = document.getElementById('starMsgArea');
                    msgDiv.classList.remove('hidden');
                    msgDiv.innerHTML = "If you found this star, you deserve to know one more thing: meeting you is still one of my favorite memories.";
                    setTimeout(() => msgDiv.classList.add('hidden'), 4500);
                } else {
                    const msgDiv = document.getElementById('starMsgArea');
                    msgDiv.classList.remove('hidden');
                    msgDiv.innerHTML = "✨ you already found this star ✨";
                    setTimeout(() => msgDiv.classList.add('hidden'), 1800);
                }
            });
            container.appendChild(hiddenStar);
        }
        document.querySelector('[data-opt="stars"]').addEventListener('click', () => {
            screenMenu.classList.add('hidden');
            starsDiv.classList.remove('hidden');
            buildStars();
            if(typeof canvasConfetti !== 'undefined') canvasConfetti({ particleCount: 80, spread: 65, origin: {y:0.65}, colors: ['#ffea9f','#ffcf6e'] });
        });
        document.getElementById('backFromStars').addEventListener('click', () => {
            starsDiv.classList.add('hidden');
            screenMenu.classList.remove('hidden');
        });

        document.getElementById('resetFromMenu').addEventListener('click', () => {
            screenMenu.classList.add('hidden');
            screenCode.classList.remove('hidden');
            document.getElementById('codeInput').value = '';
        });

        const script = document.createElement('script');
        script.src = "https://cdn.jsdelivr.net/npm/canvas-confetti@1";
        document.head.appendChild(script);
    })();
</script>
</body>
</html>
"""

components.html(html_code, height=800, scrolling=True)