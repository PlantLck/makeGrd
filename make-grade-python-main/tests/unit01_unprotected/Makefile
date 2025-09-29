pass: ../../src/*
	python3 unit.py && echo 100 >pass \
	|| ([[ "$$IS_PIPELINE" ]] && exit 1 \
	|| (echo "Press enter to debug:" && read && $(MAKE) debug && exit 1))

.PHONY: debug
debug:
	pudb unit.py
