/* Northbound theme — storefront behaviour. No dependencies. */
(function () {
  'use strict';

  var theme = window.theme || {};
  var strings = theme.strings || {};

  /* ---------- Helpers ---------- */

  function formatMoney(cents, format) {
    var fmt = format || theme.moneyFormat || '${{amount}}';
    var placeholder = /\{\{\s*(\w+)\s*\}\}/;
    var match = fmt.match(placeholder);
    var style = match ? match[1] : 'amount';

    function withDelimiters(number, precision, thousands, decimal) {
      var fixed = (number / 100).toFixed(precision);
      var parts = fixed.split('.');
      var whole = parts[0].replace(/(\d)(?=(\d{3})+(?!\d))/g, '$1' + thousands);
      return whole + (parts[1] ? decimal + parts[1] : '');
    }

    var value;
    switch (style) {
      case 'amount_no_decimals': value = withDelimiters(cents, 0, ',', '.'); break;
      case 'amount_with_comma_separator': value = withDelimiters(cents, 2, '.', ','); break;
      case 'amount_no_decimals_with_comma_separator': value = withDelimiters(cents, 0, '.', ','); break;
      case 'amount_with_space_separator': value = withDelimiters(cents, 2, ' ', ','); break;
      case 'amount_with_apostrophe_separator': value = withDelimiters(cents, 2, "'", '.'); break;
      default: value = withDelimiters(cents, 2, ',', '.');
    }
    // Merchant money formats may contain HTML (e.g. <span class=money>); strip it for textContent use.
    return fmt.replace(placeholder, value).replace(/<[^>]*>/g, '');
  }

  function displayMoney(cents) {
    return formatMoney(cents, theme.showCurrencyCode ? theme.moneyWithCurrencyFormat : theme.moneyFormat);
  }

  function updateCartCount(count) {
    document.querySelectorAll('[data-cart-count]').forEach(function (el) {
      el.textContent = count;
      el.hidden = count === 0;
    });
  }

  /* ---------- Mobile navigation ---------- */

  function initMenu() {
    var toggle = document.querySelector('[data-menu-toggle]');
    var nav = document.querySelector('[data-site-nav]');
    if (!toggle || !nav) return;
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('is-open', !open);
    });
    // Close other dropdowns when one opens (desktop).
    var dropdowns = nav.querySelectorAll('details');
    dropdowns.forEach(function (d) {
      d.addEventListener('toggle', function () {
        if (!d.open) return;
        dropdowns.forEach(function (other) { if (other !== d) other.open = false; });
      });
    });
    document.addEventListener('click', function (e) {
      if (!nav.contains(e.target)) dropdowns.forEach(function (d) { d.open = false; });
    });
  }

  /* ---------- Announcement rotator ---------- */

  function initAnnouncements() {
    var rotator = document.querySelector('[data-announcement-rotator]');
    if (!rotator) return;
    var items = rotator.querySelectorAll('.announcement__item');
    if (items.length < 2 || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var index = 0;
    setInterval(function () {
      items[index].hidden = true;
      index = (index + 1) % items.length;
      items[index].hidden = false;
    }, 5000);
  }

  /* ---------- Auto-submitting selects (sort, country, language) ---------- */

  function initAutosubmit() {
    document.querySelectorAll('.js-autosubmit').forEach(function (select) {
      select.addEventListener('change', function () { select.form.submit(); });
    });
  }

  /* ---------- Product page ---------- */

  function initGallery(section) {
    var gallery = section.querySelector('[data-gallery]');
    if (!gallery) return null;

    function show(mediaId) {
      var target = gallery.querySelector('[data-media-id="' + mediaId + '"]');
      if (!target) return;
      gallery.querySelectorAll('[data-media-id]').forEach(function (item) {
        item.hidden = item !== target;
        if (item.hidden) item.querySelectorAll('video').forEach(function (v) { v.pause(); });
      });
      gallery.querySelectorAll('[data-media-target]').forEach(function (btn) {
        if (btn.getAttribute('data-media-target') === String(mediaId)) btn.setAttribute('aria-current', 'true');
        else btn.removeAttribute('aria-current');
      });
    }

    gallery.querySelectorAll('[data-media-target]').forEach(function (btn) {
      btn.addEventListener('click', function () { show(btn.getAttribute('data-media-target')); });
    });
    return show;
  }

  function initVariantPicker(section, product, showMedia) {
    var inputs = section.querySelectorAll('[data-option-index]');
    var idInput = section.querySelector('[data-variant-id]');
    if (!inputs.length || !idInput) return;

    var submit = section.querySelector('[data-add-to-cart]');
    var priceEl = section.querySelector('[data-price]');

    function selectedOptions() {
      var values = [];
      inputs.forEach(function (input) {
        if (input.checked) values[Number(input.getAttribute('data-option-index'))] = input.value;
      });
      return values;
    }

    function findVariant(options) {
      return product.variants.find(function (v) {
        return v.options.every(function (value, i) { return value === options[i]; });
      });
    }

    // Strike through values that cannot form an available variant with the other current selections.
    function markAvailability(options) {
      inputs.forEach(function (input) {
        var i = Number(input.getAttribute('data-option-index'));
        var candidate = options.slice();
        candidate[i] = input.value;
        var match = findVariant(candidate);
        var label = section.querySelector('label[for="' + input.id + '"]');
        if (label) label.classList.toggle('is-unavailable', !match || !match.available);
      });
    }

    function updatePrice(variant) {
      if (!priceEl) return;
      var current = priceEl.querySelector('[data-price-current]');
      var compare = priceEl.querySelector('[data-price-compare]');
      var savings = priceEl.querySelector('[data-price-savings]');
      var onSale = variant.compare_at_price && variant.compare_at_price > variant.price;
      if (current) current.textContent = displayMoney(variant.price);
      priceEl.classList.toggle('price--on-sale', !!onSale);
      priceEl.classList.toggle('price--sold-out', !variant.available);
      if (compare) {
        compare.hidden = !onSale;
        if (onSale) compare.textContent = displayMoney(variant.compare_at_price);
      }
      if (savings) {
        savings.hidden = !onSale;
        if (onSale) {
          var pct = Math.floor(((variant.compare_at_price - variant.price) * 100) / variant.compare_at_price);
          savings.textContent = (strings.save || 'Save __PERCENT__%').replace('__PERCENT__', pct);
        }
      }
    }

    function onChange() {
      var options = selectedOptions();
      options.forEach(function (value, i) {
        var label = section.querySelector('[data-option-label="' + i + '"]');
        if (label) label.textContent = value;
      });
      markAvailability(options);

      var variant = findVariant(options);
      if (!variant) {
        if (submit) { submit.disabled = true; submit.textContent = strings.unavailable; }
        return;
      }
      idInput.value = variant.id;
      updatePrice(variant);
      if (submit) {
        submit.disabled = !variant.available;
        submit.textContent = variant.available ? strings.addToCart : strings.soldOut;
      }
      if (variant.featured_media && showMedia) showMedia(variant.featured_media.id);

      var url = new URL(window.location.href);
      url.searchParams.set('variant', variant.id);
      window.history.replaceState({}, '', url.toString());
    }

    inputs.forEach(function (input) { input.addEventListener('change', onChange); });
    markAvailability(selectedOptions());
  }

  function initQuantity(section) {
    section.querySelectorAll('[data-qty-step]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var input = btn.parentElement.querySelector('input[type="number"]');
        var next = Math.max(1, (parseInt(input.value, 10) || 1) + Number(btn.getAttribute('data-qty-step')));
        input.value = next;
      });
    });
  }

  function initAddToCart(section) {
    var form = section.querySelector('.js-product-form');
    if (!form || theme.cartBehavior === 'redirect') return;
    var submit = form.querySelector('[data-add-to-cart]');
    var message = form.querySelector('[data-form-message]');

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var label = submit.textContent;
      submit.disabled = true;
      submit.setAttribute('aria-busy', 'true');
      submit.textContent = strings.adding;
      message.hidden = true;

      fetch(theme.routes.cartAdd + '.js', {
        method: 'POST',
        headers: { Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
        body: new FormData(form)
      })
        .then(function (res) {
          return res.json().then(function (data) {
            if (!res.ok) throw new Error(data.description || data.message || strings.addError);
            return data;
          });
        })
        .then(function () { return fetch(theme.routes.cart + '.js', { headers: { Accept: 'application/json' } }); })
        .then(function (res) { return res.json(); })
        .then(function (cart) {
          updateCartCount(cart.item_count);
          message.className = 'form-message form-message--success';
          message.textContent = strings.added + ' ';
          var link = document.createElement('a');
          link.href = theme.routes.cart;
          link.textContent = strings.viewCart;
          message.appendChild(link);
          message.hidden = false;
          document.dispatchEvent(new CustomEvent('theme:cart:added', { detail: { cart: cart } }));
        })
        .catch(function (err) {
          message.className = 'form-message form-message--error';
          message.textContent = err.message || strings.addError;
          message.hidden = false;
        })
        .finally(function () {
          submit.disabled = false;
          submit.removeAttribute('aria-busy');
          submit.textContent = label;
        });
    });
  }

  /* ---------- Delivery estimate ---------- */

  function addBusinessDays(date, days) {
    var result = new Date(date);
    var added = 0;
    while (added < days) {
      result.setDate(result.getDate() + 1);
      var day = result.getDay();
      if (day !== 0 && day !== 6) added++;
    }
    return result;
  }

  function initDeliveryEstimates() {
    document.querySelectorAll('[data-delivery-estimate]').forEach(function (el) {
      var min = Number(el.getAttribute('data-min-days'));
      var max = Number(el.getAttribute('data-max-days'));
      var cutoff = Number(el.getAttribute('data-cutoff-hour'));
      var now = new Date();
      // Orders after the cut-off (or on weekends) start processing the next business day.
      var start = now;
      if (now.getHours() >= cutoff || now.getDay() === 0 || now.getDay() === 6) start = addBusinessDays(now, 1);
      var fmt;
      try {
        fmt = new Intl.DateTimeFormat(theme.locale || undefined, { weekday: 'short', month: 'short', day: 'numeric' });
      } catch (e) {
        fmt = new Intl.DateTimeFormat(undefined, { weekday: 'short', month: 'short', day: 'numeric' });
      }
      var template = strings.deliveryEstimate || 'Arrives {start} to {end}';
      el.textContent = template
        .replace('{start}', fmt.format(addBusinessDays(start, min)))
        .replace('{end}', fmt.format(addBusinessDays(start, max)));
    });
  }

  function initProducts() {
    document.querySelectorAll('[data-product-section]').forEach(function (section) {
      var jsonEl = section.querySelector('[data-product-json]');
      var product = jsonEl ? JSON.parse(jsonEl.textContent) : null;
      var showMedia = initGallery(section);
      if (product) initVariantPicker(section, product, showMedia);
      initQuantity(section);
      initAddToCart(section);
    });
  }

  /* ---------- Cart page ---------- */

  function initCart() {
    var form = document.querySelector('.js-cart-form');
    if (!form) return;
    var timer;
    form.querySelectorAll('.js-cart-qty').forEach(function (input) {
      input.addEventListener('change', function () {
        clearTimeout(timer);
        // Submitting with name=update recalculates totals and the free-shipping bar server-side.
        timer = setTimeout(function () {
          var update = form.querySelector('.js-cart-update');
          if (form.requestSubmit && update) form.requestSubmit(update);
          else form.submit();
        }, 400);
      });
    });
  }

  function init() {
    initMenu();
    initAnnouncements();
    initAutosubmit();
    initProducts();
    initDeliveryEstimates();
    initCart();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();

  theme.formatMoney = formatMoney;
  window.theme = theme;
})();
