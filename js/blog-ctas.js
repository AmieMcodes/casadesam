const blogCtas = {
top: `
  <section class="blog-cta blog-cta-top" data-cta-slot="top">
    <p class="blog-cta-label">Planning for your loved one</p>
    <h2 class="blog-cta-title">Looking for help making decisions for your loved one?</h2>
    <p class="blog-cta-copy">
      <em>The ROI of Independence</em> walks through how I decided to best use my energy
      for Sam’s future. <em>If Something Happened Tonight</em> is a practical, self-paced
      guide to preparing for a time when you may not be able to provide care.
    </p>
    <a
      class="blog-cta-button"
      href="https://casadesam.org/store"
    >
      Explore the Store
    </a>
  </section>
`,

  bottom: `
    <section class="blog-cta blog-cta-bottom" data-cta-slot="bottom">
      <p class="blog-cta-label">Help Shape the Beginning</p>
      <h2 class="blog-cta-title">Casa de SAM plans to open its doors in 2035.</h2>
      <p class="blog-cta-copy">
        There is so much work to do between now and then. We are currently
        looking for thoughtful, mission-aligned founding board members.
      </p>
      <button
        class="blog-cta-button"
        type="button"
        data-open-gustavo
      >
        Ask Gustavo for More Information
      </button>
    </section>
  `
};

document.querySelectorAll("[data-blog-cta]").forEach((slot) => {
  const type = slot.dataset.blogCta;

  if (blogCtas[type]) {
    slot.innerHTML = blogCtas[type];
  }
});

document.addEventListener("click", (event) => {
  const button = event.target.closest("[data-open-gustavo]");
  if (!button) return;

  document.querySelector(".gustavo-launch")?.click();
});
