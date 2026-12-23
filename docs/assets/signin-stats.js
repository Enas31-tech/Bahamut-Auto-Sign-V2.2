(() => {
  'use strict';
  const status = document.getElementById('stats-status');
  const fields = ['signed_days', 'verified_days', 'streak_days'];
  const countIds = ['stats-signed', 'stats-verified', 'stats-streak'];
  const fmt = new Intl.DateTimeFormat('zh-TW', { timeZone: 'Asia/Taipei', dateStyle: 'medium', timeStyle: 'short', hour12: false });
  function unavailable() {
    status.textContent = '目前無法取得已驗證統計，不以排程執行次數代替。';
    status.dataset.state = 'unavailable';
  }
  async function load() {
    try {
      const response = await fetch('assets/signin-stats.json', { cache: 'no-store', credentials: 'omit' });
      if (!response.ok) throw new Error('unavailable');
      const data = await response.json();
      if (!data || data.version !== 1 || !fields.every(key => Number.isSafeInteger(data[key]) && data[key] >= 0) || data.signed_days > data.verified_days || data.streak_days > data.verified_days || data.verified_days === 0 || typeof data.last_verified_at !== 'string') throw new Error('invalid');
      const verified = new Date(data.last_verified_at);
      const age = Date.now() - verified.getTime();
      if (!Number.isFinite(age) || age < -300000) throw new Error('invalid time');
      fields.forEach((key, index) => { document.getElementById(countIds[index]).textContent = data[key].toLocaleString('zh-TW'); });
      status.textContent = '最後驗證：' + fmt.format(verified) + '（台灣時間）' + (age > 48 * 60 * 60 * 1000 ? ' · 已超過 48 小時，待下一次同步' : '');
      status.dataset.state = age > 48 * 60 * 60 * 1000 ? 'stale' : 'ready';
    } catch {
      unavailable();
    }
  }
  void load();
})();
