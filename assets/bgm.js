/* 2026-12-31 곰곰히 뮤직 BGM 플레이어 (픽스유 공식 홈페이지 6페이지 공용)
 * 첫 곡 과메기 플로우(로컬 mp3) → 끝나거나 "다음 곡"을 누르면 유튜브 @gomgomhi_music 18곡 랜덤.
 * 기본 OFF · preload=none · 볼륨 0.3 · 유튜브 IFrame API 는 버튼을 누른 뒤에만 불러온다.
 * 곡 순서는 셔플백(18곡을 한 바퀴에 한 번씩) · 직전 곡은 바로 다시 나오지 않는다.
 * 곡 목록은 2026-12-31 유튜브 @gomgomhi_music (UCOkcxcLOc_5WTZsAW9WyWBw) Videos 탭 실측 18곡
 * = 재생목록 PLHTyMV5o7_Lw 6곡 · PLLYIfEBZD4VU 7곡 · PLOuQIstbpj7c 5곡 합집합 · 18곡 모두 oembed 200(퍼가기 허용).
 * 각 줄은 [videoId · 표시 이름] 이고 표시 이름은 실제 유튜브 제목에 있는 말 그대로 옮겼다.
 */
(function () {
  var a = document.getElementById('bgm-audio');
  var b = document.getElementById('bgm-btn');
  var n = document.getElementById('bgm-next');
  var box = document.getElementById('bgm-yt');
  if (!a || !b || !n || !box) return;

  var JA = (document.documentElement.lang || '').indexOf('ja') === 0;
  var FIRST = ['u3-0QDtjBrk', '과메기 플로우'];
  var POOL = [
    ['OX7t4-NfXx8', '고기압'],
    ['hS2u_gFzB5g', '시간의 수제선'],
    ['xGUWcWm1Vaw', '보호자'],
    ['bpJEP_d9HbE', '개밥바라기별'],
    ['RqM7j_XQd1o', '설레임'],
    ['EY5nicRxZBM', '우중유리'],
    ['s1UqZ2k8qHk', '고양이별'],
    ['6aZuhpO8LHA', '너의 자리'],
    ['WH1S1ueWJt8', '뿌리부터'],
    ['uOckyYjFGJU', '소비기한'],
    ['Bc5p9AjKPoA', '수장'],
    ['G6r3t0bkRYM', '물비늘처럼'],
    ['FbLm1JB8TTE', '사랑은 노란색'],
    ['pNWPBASQPAg', '사랑은 노란색 (영어)'],
    ['8G-XFbhnDnQ', '유실물'],
    ['exhay2QwNfg', '나로의 귀환'],
    ['LHbXtan2o6Y', '초록색 부고'],
    ['xvgsocpDPUc', '역설']
  ];

  var cur = FIRST;
  var mode = 'local';
  var playing = false;
  var bag = [];
  var last = '';
  var api = '';
  var yt = null;
  var ytReady = false;
  var pending = null;
  var fails = 0;
  var guard = 0;

  a.volume = 0.3;

  function paint() {
    b.textContent = (playing ? '❚❚ ' : '♪ ') + cur[1];
    b.setAttribute('aria-pressed', playing ? 'true' : 'false');
    b.setAttribute('aria-label', JA ? 'BGM「' + cur[1] + '」を' + (playing ? '停止' : '再生') : '배경음악 ' + cur[1] + (playing ? ' 정지' : ' 재생'));
    n.setAttribute('aria-label', JA ? '次の曲' : '다음 곡');
  }

  function pick() {
    if (!bag.length) {
      bag = POOL.slice();
      for (var i = bag.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var t = bag[i];
        bag[i] = bag[j];
        bag[j] = t;
      }
      if (last && bag[bag.length - 1][0] === last) {
        var t0 = bag[0];
        bag[0] = bag[bag.length - 1];
        bag[bag.length - 1] = t0;
      }
    }
    var it = bag.pop();
    if (it[0] === last && bag.length) {
      var alt = bag.pop();
      bag.push(it);
      it = alt;
    }
    last = it[0];
    return it;
  }

  function watch() {
    clearTimeout(guard);
    guard = setTimeout(function () {
      if (mode !== 'yt' || !yt || !yt.getPlayerState) return;
      var st = yt.getPlayerState();
      if (st !== 1 && st !== 3) {
        playing = false;
        paint();
      }
    }, 5000);
  }

  window.onYouTubeIframeAPIReady = function () {
    api = 'ready';
    if (pending) startYt();
  };

  function loadApi() {
    if (api) return;
    api = 'loading';
    var s = document.createElement('script');
    s.src = 'https://www.youtube.com/iframe_api';
    s.async = true;
    s.onerror = function () {
      api = '';
      if (pending) {
        pending = null;
        playing = false;
        paint();
      }
    };
    document.head.appendChild(s);
  }

  function startYt() {
    var tr = pending;
    pending = null;
    if (!tr || !window.YT || !YT.Player) return;
    var autoplay = playing ? 1 : 0;
    ytReady = false;
    yt = new YT.Player('bgm-yt', {
      width: '1',
      height: '1',
      videoId: tr[0],
      playerVars: { autoplay: autoplay, controls: 0, disablekb: 1, fs: 0, playsinline: 1, rel: 0, iv_load_policy: 3 },
      events: {
        onReady: function () {
          ytReady = true;
          yt.setVolume(30);
          if (pending) {
            var nx = pending;
            pending = null;
            if (playing) {
              yt.loadVideoById(nx[0]);
              watch();
            } else {
              yt.cueVideoById(nx[0]);
            }
          } else if (playing) {
            yt.playVideo();
            watch();
          }
        },
        onStateChange: function (e) {
          if (e.data === 1 || e.data === 3) {
            playing = true;
            fails = 0;
            clearTimeout(guard);
            paint();
          } else if (e.data === 2) {
            playing = false;
            paint();
          } else if (e.data === 0) {
            playing = false;
            nextTrack();
          }
        },
        onError: function () {
          fails += 1;
          if (fails < 3) nextTrack();
          else {
            playing = false;
            paint();
          }
        }
      }
    });
  }

  function ytPlay(tr) {
    cur = tr;
    mode = 'yt';
    playing = true;
    paint();
    if (api !== 'ready' || !window.YT || !YT.Player) {
      pending = tr;
      loadApi();
      return;
    }
    if (!yt) {
      pending = tr;
      startYt();
      return;
    }
    if (!ytReady) {
      pending = tr;
      return;
    }
    yt.loadVideoById(tr[0]);
    yt.setVolume(30);
    watch();
  }

  function nextTrack() {
    ytPlay(pick());
  }

  b.addEventListener('click', function () {
    if (mode === 'local') {
      if (a.paused) {
        var p = a.play();
        if (p && p.then) p.then(function () { playing = true; paint(); }, function () { playing = false; paint(); });
        else { playing = true; paint(); }
        loadApi();
      } else {
        a.pause();
      }
      return;
    }
    if (playing) {
      if (yt && yt.pauseVideo) yt.pauseVideo();
      playing = false;
      paint();
    } else {
      playing = true;
      paint();
      if (yt && ytReady && yt.playVideo) {
        yt.playVideo();
        watch();
      } else if (api === 'ready' && window.YT && YT.Player) {
        pending = cur;
        if (!yt) startYt();
      } else {
        pending = cur;
        loadApi();
      }
    }
  });

  n.addEventListener('click', function () {
    if (mode === 'local' && !a.paused) a.pause();
    fails = 0;
    nextTrack();
  });

  a.addEventListener('play', function () { if (mode === 'local') { playing = true; paint(); } });
  a.addEventListener('pause', function () { if (mode === 'local') { playing = false; paint(); } });
  a.addEventListener('ended', function () { if (mode === 'local') nextTrack(); });
})();
