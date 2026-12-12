# Web security lab: bounded link discovery

The source lab studies public domain records and crawls the designated practice site, `books.toscrape.com`. Public registration and DNS records can show a registrar or hosting network, but cannot prove who operates an origin server or whether a host is vulnerable. Those observations change over time, so this repository does not freeze someone else's lookup results.

Run `python3 spider.py --limit 10` to discover up to ten HTML pages on the practice site. The crawler follows links in breadth-first order, removes fragments, stays on the starting host, waits at least two seconds between requests, and sets a ten-second timeout. Network access is required. A local HTML file exposes only its own links; following them is necessary to map further pages. This is an exercise in controlled enumeration, not a vulnerability scanner.
