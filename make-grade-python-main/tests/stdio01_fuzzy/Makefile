differ = delta --side-by-side --navigate --max-line-length 0 --wrap-max-lines unlimited

pass: ../../src/*
	python3 ../../src/main.py <std.in >std.out
	python3 ../../.admin_files/fuzzydiffer.py std.goal std.out >pass \
	|| ([[ "$$IS_PIPELINE" ]] && exit 1 \
	|| (echo -e "$$($(differ) std.goal std.out)\nPress enter to debug (type std.in yourself):" && read && $(MAKE) debug && exit 1))

.PHONY: debug
debug:
	pudb ../../src/main.py
