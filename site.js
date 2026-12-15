// 设备切换：data-device 决定显示电脑还是手机的图和步骤
const root = document.documentElement;
const switchButtons = document.querySelectorAll('.switch button');
let onDevice = () => {};

function setDevice(device) {
  root.dataset.device = device;
  localStorage.setItem('device', device);
  const url = new URL(location);
  url.searchParams.set('d', device);
  history.replaceState(null, '', url);
  switchButtons.forEach((b) => b.setAttribute('aria-pressed', b.value === device));
  onDevice(device);
}
switchButtons.forEach((b) => {
  b.setAttribute('aria-pressed', b.value === root.dataset.device);
  b.onclick = () => setDevice(b.value);
});

// 手机上的目录
const menu = document.querySelector('.menu');
const closeMenu = () => { root.classList.remove('menu-open'); menu.setAttribute('aria-expanded', false); };
menu.onclick = () => menu.setAttribute('aria-expanded', root.classList.toggle('menu-open'));
document.querySelector('.side').addEventListener('click', (e) => { if (e.target.closest('a')) closeMenu(); });
addEventListener('keydown', (e) => { if (e.key === 'Escape') closeMenu(); });

// 功能总结：带 # 的链接直接展开那一项
function openTarget() {
  const item = location.hash && document.getElementById(location.hash.slice(1));
  if (item?.tagName === 'DETAILS') { item.open = true; item.scrollIntoView(); }
}
addEventListener('hashchange', openTarget);
openTarget();

// 图片点开看大图
document.querySelectorAll('.shot img').forEach((img) => { img.onclick = () => open(img.src); });

// 背景图调暗：点一档看效果
document.querySelectorAll('.dim').forEach((box) => {
  const buttons = box.querySelectorAll('button');
  buttons.forEach((b) => {
    b.onclick = () => {
      box.dataset.level = b.value;
      buttons.forEach((x) => x.setAttribute('aria-pressed', x === b));
    };
  });
});

// 复制安装地址
const copy = document.getElementById('copy');
if (copy) {
  copy.onclick = async () => {
    const repo = document.getElementById('repo');
    try {
      await navigator.clipboard.writeText(repo.textContent);
      copy.textContent = '已复制';
      setTimeout(() => { copy.textContent = '复制'; }, 2000);
    } catch {
      getSelection().selectAllChildren(repo);
    }
  };
}

// 首页：选设备，再带着认位置
const tour = document.querySelector('.tour');
if (tour) {
  // at 是 [左, 上, 宽, 高]，按截图的页面像素（电脑 1280×800，手机 390×844）
  const TOURS = {
    desk: {
      width: 1280, height: 800, zoom: 2.2,
      steps: [
        { at: [4, 214, 251, 538], title: '找以前的聊天', text: '左边的「最近」列出以前的聊天。点一行，就能接着聊。' },
        { at: [12, 48, 115, 36], title: '导入文件', text: '点「导入文件」。角色卡、预设、世界书可以一起选。' },
        { at: [133, 48, 115, 36], title: '管理预设、世界书和插件', text: '点「全局工具箱」。酒馆里装的预设、世界书、正则、美化和插件都在这里。' },
        { at: [360, 10, 199, 28], title: '换存档，开新聊天', text: '点「存档」，换成这张卡的另一段聊天。点「新聊天」，从头开始。' },
        { at: [893, 10, 332, 28], title: '换预设、模型和人设', text: '这里写着现在用的预设、模型、世界书数量和人设。点哪一个，就能改哪一个。' },
        { at: [1233, 10, 31, 28], title: '调整正在聊的卡', text: '点这个图标，打开「聊天工具箱」。在里面给这张卡选专用的预设，也能看花了多少钱。' },
        { at: [80, 13, 46, 23], title: '更新工具箱', text: '有新版本时，版本号会变成「更新」按钮。点它就能更新。' },
        { at: [95, 765, 87, 27], title: '换回原版界面', text: '点「原版界面」。想再打开时，点输入框旁边的魔法棒，再点「打开红鸟三栏界面」。' },
      ],
    },
    phone: {
      width: 390, height: 844, zoom: 1.5,
      steps: [
        { at: [4, 6, 40, 40], title: '打开左栏', text: '点左上角的「☰」。找聊天、导入文件和更新都在里面。' },
        { left: true, at: [4, 240, 322, 530], title: '找以前的聊天', text: '「最近」列出以前的聊天。点一行，就能接着聊。' },
        { left: true, at: [12, 52, 150, 42], title: '导入文件', text: '点「导入文件」。角色卡、预设、世界书可以一起选。' },
        { left: true, at: [168, 52, 150, 42], title: '管理预设、世界书和插件', text: '点「全局工具箱」。酒馆里装的预设、世界书、正则、美化和插件都在这里。' },
        { left: true, at: [76, 10, 54, 32], title: '更新工具箱', text: '有新版本时，版本号会变成「更新」按钮。点它就能更新。' },
        { left: true, at: [100, 800, 92, 36], title: '换回原版界面', text: '点「原版界面」。想再打开时，点输入框旁边的魔法棒，再点「打开红鸟三栏界面」。' },
        { at: [258, 6, 40, 40], title: '换存档', text: '回到聊天，点右上角的钟表图标，换成这张卡的另一段聊天。' },
        { at: [302, 6, 40, 40], title: '换人设', text: '点你的人设头像，换成另一个人设。' },
        { at: [346, 6, 40, 40], title: '调整正在聊的卡', text: '点这个图标，打开「聊天工具箱」。在里面给这张卡选专用的预设，也能看花了多少钱。' },
      ],
    },
  };
  const list = tour.querySelector('ol');
  const next = tour.querySelector('.next');
  const prev = tour.querySelector('.prev');
  const install = tour.querySelector('.to-install');
  let device = null;
  let index = 0;

  // 镜头移到当前这一处，并把它圈出来
  function aim() {
    if (!device) return;
    const { width, height, zoom, steps } = TOURS[device];
    const [x, y, w, h] = steps[index].at;
    const screen = tour.querySelector(`.${device} .screen`);
    const W = screen.clientWidth;
    const H = screen.clientHeight;
    const s = W / width;
    const z = Math.max(1, Math.min(zoom, (W * 0.8) / (w * s), (H * 0.8) / (h * s)));
    const clamp = (v, size) => Math.min(0, Math.max(size - size * z, v));
    const tx = clamp(W / 2 - (x + w / 2) * s * z, W);
    const ty = clamp(H / 2 - (y + h / 2) * s * z, H);
    const cam = screen.querySelector('.cam');
    cam.style.transform = `translate(${tx}px, ${ty}px) scale(${z})`;
    cam.classList.toggle('left', !!steps[index].left);
    const spot = screen.querySelector('.spot');
    const pad = 4;
    spot.style.left = `${((x - pad) / width) * 100}%`;
    spot.style.top = `${((y - pad) / height) * 100}%`;
    spot.style.width = `${((w + pad * 2) / width) * 100}%`;
    spot.style.height = `${((h + pad * 2) / height) * 100}%`;
  }

  function show(i) {
    index = i;
    const { steps } = TOURS[device];
    [...list.children].forEach((li, n) => {
      li.classList.toggle('on', n === i);
      li.querySelector('button').setAttribute('aria-expanded', n === i);
    });
    tour.querySelector('.count').textContent = `${i + 1} / ${steps.length}`;
    const last = i === steps.length - 1;
    prev.disabled = i === 0;
    next.hidden = last;
    install.hidden = !last;
    aim();
  }

  function start(d) {
    device = d;
    tour.dataset.pick = d;
    list.replaceChildren(...TOURS[d].steps.map(({ title, text }, n) => {
      const li = document.createElement('li');
      const button = document.createElement('button');
      const p = document.createElement('p');
      button.type = 'button';
      button.textContent = title;
      button.onclick = () => show(n);
      p.textContent = text;
      li.append(button, p);
      return li;
    }));
    show(0);
  }

  const pick = (d) => {
    setDevice(d);
    start(d);
    if (innerWidth < 1000) tour.scrollIntoView();
  };
  tour.querySelectorAll('.choose button').forEach((b) => { b.onclick = () => pick(b.value); });
  tour.querySelectorAll('.device').forEach((el) => {
    el.onclick = () => {
      if (!device) pick(el.value);
      else if (!next.hidden) show(index + 1);
    };
  });
  next.onclick = () => show(index + 1);
  prev.onclick = () => show(index - 1);
  tour.querySelector('.again').onclick = () => { device = null; delete tour.dataset.pick; };
  onDevice = (d) => { if (device && d !== device) start(d); };
  new ResizeObserver(aim).observe(tour.querySelector('.stage'));
}
