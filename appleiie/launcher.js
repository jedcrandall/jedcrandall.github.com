// Show an actionable error if the hardware bundle has not been built yet.
(() => {
    const script = document.createElement('script');
    script.src = new URL('./dist/lab.js', document.currentScript.src).href;
    script.onerror = () => {
        document.querySelector('#boot-status').textContent = 'Build required: run python3 tools/build.py, then serve the generated site/ folder.';
        document.querySelector('#status').textContent = 'The emulator bundle is missing or could not load. See README.md for setup.';
    };
    document.head.append(script);
})();
