(() => {
    const grid = document.getElementById("product-grid");
    if (!grid) return;

    const apiUrl = grid.dataset.apiUrl;
    const placeholderUrl = grid.dataset.placeholderUrl;
    const countEl = document.getElementById("product-count");
    const cardTemplate = document.getElementById("product-card-template");
    const skeletonTemplate = document.getElementById("skeleton-template");

    const modal = document.getElementById("product-modal");
    const modalClose = modal.querySelector(".modal-close");
    const modalImage = document.getElementById("modal-image");
    const modalTitle = document.getElementById("modal-title");
    const modalSubtitle = document.getElementById("modal-subtitle");
    const modalPrice = document.getElementById("modal-price");
    const modalRating = document.getElementById("modal-rating");
    const modalBadge = document.getElementById("modal-badge");
    const modalDescription = document.getElementById("modal-description");
    const modalStock = document.getElementById("modal-stock");
    const modalSource = document.getElementById("modal-source");

    const priceFormatter = new Intl.NumberFormat("en-PH", {
        style: "currency",
        currency: "PHP",
        minimumFractionDigits: 0,
        maximumFractionDigits: 0,
    });
    const ratingFormatter = new Intl.NumberFormat("en-PH", {
        minimumFractionDigits: 1,
        maximumFractionDigits: 1,
    });
    const reviewFormatter = new Intl.NumberFormat("en-PH");

    let lastFocused = null;

    function formatPrice(value) {
        return priceFormatter.format(Number(value));
    }

    function renderSkeletons() {
        grid.replaceChildren();
        if (!skeletonTemplate) return;
        for (let index = 0; index < 8; index += 1) {
            grid.append(skeletonTemplate.content.cloneNode(true));
        }
    }

    function setStars(element, rating) {
        const width = Math.max(0, Math.min(100, (Number(rating) / 5) * 100));
        element.style.setProperty("--rating-width", `${width}%`);
    }

    function imageWithFallback(image, source, alt) {
        image.src = source || placeholderUrl;
        image.alt = alt;
        image.addEventListener(
            "error",
            () => {
                image.src = placeholderUrl;
            },
            { once: true }
        );
    }

    function renderProducts(products) {
        grid.replaceChildren();
        const fragment = document.createDocumentFragment();

        products.forEach((product) => {
            const card = cardTemplate.content.firstElementChild.cloneNode(true);
            const image = card.querySelector(".card-open img");
            const openButton = card.querySelector(".card-open");
            const badge = card.querySelector(".badge");
            const heart = card.querySelector(".heart");
            const ratingRow = card.querySelector(".card-rating");
            const stars = card.querySelector(".stars");

            imageWithFallback(image, product.image_url, product.name);
            openButton.setAttribute("aria-label", `View details for ${product.name}`);

            if (product.badge_label) {
                badge.textContent = product.badge_label;
                badge.dataset.badge = product.badge;
                badge.hidden = false;
            }

            heart.setAttribute("aria-label", `Save ${product.name}`);
            heart.setAttribute("aria-pressed", "false");
            heart.addEventListener("click", () => {
                const isSaved = heart.classList.toggle("is-saved");
                heart.setAttribute("aria-pressed", String(isSaved));
                heart.setAttribute(
                    "aria-label",
                    `${isSaved ? "Remove" : "Save"} ${product.name}`
                );
            });

            card.querySelector(".card-title").textContent = product.name;
            card.querySelector(".card-subtitle").textContent = product.subtitle;
            card.querySelector(".card-price").textContent = formatPrice(product.price);

            setStars(stars, product.rating);
            card.querySelector(".rating-value").textContent = ratingFormatter.format(
                Number(product.rating)
            );
            card.querySelector(".review-count").textContent = `(${reviewFormatter.format(
                product.review_count
            )})`;
            ratingRow.setAttribute(
                "aria-label",
                `Rated ${ratingFormatter.format(Number(product.rating))} out of 5 from ${reviewFormatter.format(
                    product.review_count
                )} reviews`
            );

            const open = () => openModal(product, openButton);
            openButton.addEventListener("click", open);
            card.querySelector(".details").addEventListener("click", open);

            fragment.append(card);
        });

        grid.append(fragment);
    }

    function openModal(product, trigger) {
        lastFocused = trigger || document.activeElement;

        imageWithFallback(modalImage, product.image_url, product.name);
        modalTitle.textContent = product.name;
        modalSubtitle.textContent = product.subtitle;
        modalPrice.textContent = formatPrice(product.price);
        modalDescription.textContent = product.description;

        modalBadge.hidden = !product.badge_label;
        if (product.badge_label) {
            modalBadge.textContent = product.badge_label;
            modalBadge.dataset.badge = product.badge;
        }

        modalRating.replaceChildren();
        const stars = document.createElement("span");
        stars.className = "stars";
        stars.setAttribute("aria-hidden", "true");
        stars.textContent = "\u2605\u2605\u2605\u2605\u2605";
        setStars(stars, product.rating);

        const ratingValue = document.createElement("span");
        ratingValue.className = "rating-value";
        ratingValue.textContent = ratingFormatter.format(Number(product.rating));

        const reviewCount = document.createElement("span");
        reviewCount.className = "review-count";
        reviewCount.textContent = `(${reviewFormatter.format(product.review_count)} reviews)`;

        modalRating.append(stars, ratingValue, reviewCount);
        modalRating.setAttribute(
            "aria-label",
            `Rated ${ratingFormatter.format(Number(product.rating))} out of 5 from ${reviewFormatter.format(
                product.review_count
            )} reviews`
        );

        if (product.in_stock) {
            modalStock.textContent =
                product.stock <= 10
                    ? `Only ${product.stock} left in stock`
                    : `In stock \u00b7 ${product.stock} available`;
        } else {
            modalStock.textContent = "Out of stock";
        }
        modalStock.classList.toggle("is-low", Boolean(product.in_stock) && product.stock <= 10);
        modalStock.classList.toggle("is-out", !product.in_stock);

        modalSource.hidden = !product.source_url;
        modalSource.href = product.source_url || "#";

        modal.hidden = false;
        document.body.classList.add("modal-open");
        modalClose.focus();
    }

    function closeModal() {
        if (modal.hidden) return;
        modal.hidden = true;
        document.body.classList.remove("modal-open");
        if (lastFocused && typeof lastFocused.focus === "function") {
            lastFocused.focus();
        }
    }

    function trapFocus(event) {
        const focusables = Array.from(
            modal.querySelectorAll(
                'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
            )
        ).filter((element) => !element.hidden && element.offsetParent !== null);

        if (!focusables.length) return;

        const first = focusables[0];
        const last = focusables[focusables.length - 1];

        if (event.shiftKey && document.activeElement === first) {
            event.preventDefault();
            last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
            event.preventDefault();
            first.focus();
        }
    }

    function renderError() {
        grid.replaceChildren();
        const state = document.createElement("div");
        state.className = "state-card";

        const title = document.createElement("h2");
        title.textContent = "Couldn't load the collection";

        const text = document.createElement("p");
        text.textContent =
            "The product API didn't respond. Check that the server is running, then try again.";

        const retry = document.createElement("button");
        retry.type = "button";
        retry.className = "btn ghost";
        retry.textContent = "Try again";
        retry.addEventListener("click", loadProducts);

        state.append(title, text, retry);
        grid.append(state);
    }

    async function loadProducts() {
        grid.setAttribute("aria-busy", "true");
        countEl.textContent = "Loading products\u2026";
        renderSkeletons();

        try {
            const response = await fetch(apiUrl, {
                headers: { Accept: "application/json" },
            });
            if (!response.ok) {
                throw new Error(`Request failed with status ${response.status}`);
            }

            const data = await response.json();
            const products = Array.isArray(data) ? data : data.results || [];

            if (!products.length) {
                throw new Error("The API returned no products.");
            }

            renderProducts(products);
            countEl.textContent = `${products.length} products`;
        } catch (error) {
            console.error(error);
            renderError();
            countEl.textContent = "Unavailable";
        } finally {
            grid.setAttribute("aria-busy", "false");
        }
    }

    modal.querySelectorAll("[data-close-modal]").forEach((element) => {
        element.addEventListener("click", closeModal);
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            closeModal();
        } else if (event.key === "Tab" && !modal.hidden) {
            trapFocus(event);
        }
    });

    loadProducts();
})();
