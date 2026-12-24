let opening = false;
for (const gallery of document.querySelectorAll('[data-gallery]')) {
  const buttons = Array.from(gallery.querySelectorAll('[data-photo]'));
  const slides = buttons.map(button => {
    const image = button.querySelector('template').content.querySelector('img');
    return {
      src: image.src,
      srcset: image.srcset,
      width: image.width,
      height: image.height,
      alt: image.alt
    };
  });

  buttons.forEach((button, index) => {
    button.addEventListener('click', async () => {
      if (opening) return;
      opening = true;
      try {
        const { default: PhotoSwipe } = await import('/vendor/photoswipe-5.4.4/photoswipe.esm.min.js');
        const viewer = new PhotoSwipe({
          dataSource: slides,
          index,
          showHideAnimationType: 'fade',
          closeTitle: {{ i18n "gallery.close" | jsonify }},
          prevTitle: {{ i18n "gallery.previous" | jsonify }},
          nextTitle: {{ i18n "gallery.next" | jsonify }},
          zoomTitle: {{ i18n "gallery.zoom" | jsonify }},
          errorMsg: {{ i18n "gallery.error" | jsonify }}
        });
        viewer.on('afterInit', () => {
          viewer.element.setAttribute('aria-label', gallery.getAttribute('aria-label'));
        });
        viewer.init();
      } catch (error) {
        console.error(error);
        window.location.assign(slides[index].src);
      } finally {
        opening = false;
      }
    });
  });
}
