// باز و بسته کردن منو در گوشی
const menuButton = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');
if (menuButton && nav) {
    menuButton.addEventListener('click', function () {
        nav.classList.toggle('open');
        menuButton.setAttribute('aria-expanded', nav.classList.contains('open'));
    });
}

// نمایش خواناتر قیمت‌ها بدون تغییر مقدار ذخیره‌شده در پایگاه داده
const prices = document.querySelectorAll('[data-number]');
prices.forEach(function (price) {
    const value = Number(price.textContent.trim());
    if (Number.isFinite(value)) {
        price.textContent = value.toLocaleString('fa-IR');
    }
});

// جستجوی ساده در کارت‌های محصولات یا جدول داشبورد
const search = document.querySelector('[data-search]');
if (search) {
    const items = document.querySelectorAll(search.dataset.search);
    const noResults = document.querySelector('#no-results');
    search.addEventListener('input', function () {
        const query = search.value.trim().toLowerCase();
        let count = 0;
        items.forEach(function (item) {
            const found = item.textContent.toLowerCase().includes(query);
            item.hidden = !found;
            if (found) count++;
        });
        if (noResults) noResults.hidden = count > 0 || items.length === 0;
    });
}
