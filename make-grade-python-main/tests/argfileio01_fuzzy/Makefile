differ = delta --side-by-side --navigate --max-line-length 0 --wrap-max-lines unlimited

pass: ../../src/*
	python3 ../../src/main.py argfile.in argfile.out
	python3 ../../.admin_files/fuzzydiffer.py argfile.goal argfile.out >pass \
	|| ([[ "$$IS_PIPELINE" ]] && exit 1 \
	|| (echo -e "$$($(differ) argfile.goal argfile.out)\nPress enter to debug:" && read && $(MAKE) debug && exit 1))

.PHONY: debug
debug:
	pudb ../../src/main.py argfile.in argfile.out
