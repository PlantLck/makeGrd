differ = delta --side-by-side --navigate --max-line-length 0 --wrap-max-lines unlimited

pass: ../../src/cookie_flow_graph.py
	py2cfg $< --short --diffable --format svg --outfile out
	$(differ) goal.ast out.ast && echo 100 >pass || (echo "Run: py2cfg $< --debug" && exit 1)
