# Article Creation Guidelines

Anyone with a GitHub account can create new articles or improve existing ones. Please follow these guidelines to keep the wiki consistent and organized.

---

## 1. Naming & Folder Structure
* **Use lowercase and hyphens:** Name files with lowercase letters and hyphens instead of spaces (e.g., `quantum-mechanics.md`, not `Quantum Mechanics.md`).
* **Group by subject folder:** Place articles in the appropriate folder by typing the folder path in GitHub's filename field:
  * `chemistry/your-topic.md`
  * `physics/your-topic.md`
  * `user/your-username.md` *(for personal user pages)*
* **Automatic Sidebar:** You do not need to edit `_sidebar.md`. Once your Pull Request is merged, an automated bot adds your page to the sidebar using its `# Title`.

---

## 2. Standard Article Layout
Start every article with a single `# Title` heading followed by a brief lead paragraph:

```markdown
# Article Title

**Article Title** is a concise one- or two-sentence summary defining the subject.

## Overview
Main body content goes here...

## References
[^1]: Author, Year, *Source Title*.
```

---

## 3. Wiki Formatting & Formulas
* **Wikilinks:** Link to other pages using double brackets:
  * `[[chemistry/alkanes|Alkanes]]` displays **Alkanes** and links to `chemistry/alkanes.md`.
* **Footnotes:** Place `[^1]` inline and define `[^1]: Source` at the bottom.
* **Math & Chemistry Formulas:**
  * Inline math: `$E = mc^2$`
  * Block equations: `$$\int_a^b f(x)\,dx$$`
  * Chemical formulas: `$\ce{CH4 + 2O2 -> CO2 + 2H2O}$`

---

## 4. Submitting Your Page
1. Click **Commit changes...** at the top right of GitHub's editor.
2. Enter a brief summary of your new article or edit.
3. Select **Propose changes** and click **Create pull request**.
