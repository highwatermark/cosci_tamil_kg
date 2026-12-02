# Tamil Research Atlas

Open dist/index.html directly in a browser or download it from the hosted reader. Research text, Tamil excerpts, the source register and the reproduction downloads are embedded. Notes are device-local and browser storage for a local HTML file varies by browser. Publication links need internet access.

## Update the same reader

From the parent knowledge-graph checkout, run:

```sh
python3 -I scripts/science_inquiry.py check
python3 -I research-atlas/assemble.py
```

The builder reads the current curated comparisons, sources, inquiries, historical grades and review reports from the parent repository. New comparisons enter the searchable index automatically. Add the most useful cases to the guide in ui/app.js. Record data provenance and update the historical snapshot deliberately when a new audit is run. The four-book audit, five-book exports and corpus scan use distinct denominators. Keep their original dates or revision identifiers with newly added findings.

The generated dist/index.html is the portable deliverable. It is published with the rest of the site: commit the rebuilt dist/ and push to main, and the Pages workflow in the parent repository republishes it. Browser review notes are stored under the connection’s two endpoints and relation, so new evidence can be added without renumbering existing notes.
