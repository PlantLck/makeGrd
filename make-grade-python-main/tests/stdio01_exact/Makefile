differ = delta --side-by-side --navigate --max-line-length 0 --wrap-max-lines unlimited

pass: ../../src/*
	python3 ../../src/main.py <std.in >std.out
	$(differ) std.goal std.out && echo 100 >pass \
	|| ([[ "$$IS_PIPELINE" ]] && exit 1 \
	|| (echo "Press enter to debug (type std.in in yourself):" && read && $(MAKE) debug && exit 1))

.PHONY: debug
debug:
	pudb ../../src/main.py
