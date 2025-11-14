
function handleForm(formId, route, textId, outputId, extraFields = {}) {
  const form = document.getElementById(formId);
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const text = document.getElementById(textId).value.trim();
    if (!text) {
      document.getElementById(outputId).textContent = "⚠️ Please enter text.";
      return;
    }

    const formData = new FormData();
    formData.append('text', text);

    
    for (let key in extraFields) {
      formData.append(key, extraFields[key]());
    }

    try {
      const res = await fetch(route, { method: 'POST', body: formData });
      if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
      const data = await res.json();
      document.getElementById(outputId).textContent = Object.values(data)[0];
    } catch (err) {
      console.error(err);
      document.getElementById(outputId).textContent = "⚠️ Operation failed: " + err;
    }
  });
}


handleForm('translatorForm', '/translate', 'translateText', 'translatedText', {
  target: ()=>document.getElementById('translateTarget').value
});


handleForm('summarizerForm', '/summarize', 'summarizeText', 'summaryText', {
  lang: ()=>document.getElementById('summarizeLang').value
});


handleForm('proofreaderForm', '/proofread', 'proofreadText', 'proofreadedText', {
  lang: ()=>document.getElementById('proofreadLang').value
});


handleForm('writerForm', '/write', 'writeText', 'writtenText', {
  style: ()=>document.getElementById('writeStyle').value,
  lang: ()=>document.getElementById('writeLang').value
});


handleForm('rewriterForm', '/rewrite', 'rewriteText', 'rewrittenText', {
  style: ()=>document.getElementById('rewriteStyle').value,
  lang: ()=>document.getElementById('rewriteLang').value
});
