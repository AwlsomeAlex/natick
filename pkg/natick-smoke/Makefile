prefix ?= /usr
bindir ?= $(prefix)/bin

.PHONY: all install
all: smoke_c.exe smoke_cxx.exe

smoke_c.exe: hello.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -o $@ $< $(LDLIBS)

smoke_cxx.exe: hello.cpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) -std=c++17 -pthread $(LDFLAGS) -o $@ $< $(LDLIBS)

install:
	install -d "$(DESTDIR)$(bindir)"
	install -m 0755 smoke_c.exe smoke_cxx.exe "$(DESTDIR)$(bindir)/"
