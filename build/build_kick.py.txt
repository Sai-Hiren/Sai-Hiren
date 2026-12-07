#!/usr/bin/env python3
"""Builds assets/body-04.svg -- section 04, THE KICK.

Real artwork only: the gauntlet (white background knocked out to alpha) and the
Doom portrait (shot on black, feathered so no plate edge shows).

ONE hue (violet) with ONE accent (emerald). The emerald exists only while Doom
holds the frame -- it is the "restored" state, not decoration.

20 s loop. Every beat below is written in SECONDS and divided by T, so retiming
is a one-line change and cannot drift:

     0.0 -  3.0   gauntlet holds, all data violet and solid
     2.4 -  3.0   charge builds at the fingertips
     3.0          snap: white core, lens streak, shockwaves, dust
     3.1 -  4.9   collapse line runs left -> right; cells spark and crumble
     3.3 -  4.1   Doom rises out of green: flash, beam, floor ring, scan
     4.5 -  6.1   restore line runs left -> right; cells grow back emerald
     5.4          numbers return
     4.1 - 19.2   Doom holds the frame  (13.1 s)
    19.3          emerald drains, violet returns
    19.7 - 19.9   gauntlet returns

Frame zero is always the full panel: violet data + gauntlet.
"""
import os, sys, io, json, base64, math, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.normpath(os.path.join(HERE, "..", "assets"))
from textpaths import text_paths

STATS = json.load(open(os.path.join(HERE, "stats.json")))
DAYS = STATS["days"]
# the calendar's own first day, so the month ticks land where GitHub puts them
START = datetime.date.fromisoformat(STATS.get("start") or "2025-12-07")

# The calendar grid ends with a partial week that reaches into the future, so
# the raw array overstates the count. Trim it to days that have happened, or
# 04 and 05 will print different totals from the same file.
def _real(days):
    n = (datetime.date.today() - START).days + 1
    return days[:max(0, min(len(days), n))]


DAYS = _real(DAYS)

# The plate must agree with 05 and with the number GitHub prints at the top.
if sum(DAYS) != STATS["total_contributions"]:
    raise SystemExit(f"04 grid sums to {sum(DAYS)}, stats.json says "
                     f"{STATS['total_contributions']} - refusing to build")

WEEKS = 53
W, H = 1200, 552
T = 20.0

# Embedded, so build/ needs nothing but these four files.
_FONT_B64 = (
    "d09GRgABAAAAADLMAA4AAAAAXZAAAQABAAAAAAAAAAAAAAAAAAAAAAAAAABHREVGAAABRAAAAD8A"
    "AABYAuIC3kdQT1MAAAGEAAAEAQAAB74kjCpaR1NVQgAABYgAAADdAAABmN/B5l9PUy8yAAAGaAAA"
    "AFMAAABgd5iwyGNtYXAAAAa8AAABoAAAAmwa+WK8Z2FzcAAACFwAAAAIAAAACAAAABBnbHlmAAAI"
    "ZAAAI80AAEV2kNLrE2hlYWQAACw0AAAANgAAADYJStjJaGhlYQAALGwAAAAfAAAAJAkxBeZobXR4"
    "AAAsjAAAAYsAAAOMJHAiJmxvY2EAAC4YAAABxQAAAdAT/CWmbWF4cAAAL+AAAAAbAAAAIAD1AJVu"
    "YW1lAAAv/AAAAPkAAAIqLWRKJXBvc3QAADD4AAAB1AAAAqHoeoezeNoNwbENQFAYBsD71E+hUpJY"
    "QCyhsAGJBYj9S/+doAE6TV9jqDHWmMxiqbHaxF7jqHG6xF3j8Yqv5geXSAXBAHjaTIkDTCBgGIaf"
    "n2cMZ9u2L9u2bRvz4uxmNTXk2crNDZmzGrLrw0sEcJb3uCKdXb2DuZmdUJzLRTTA1hYCcUKDzEop"
    "3On3cdcDAnkqHIvkNGLvs9HAh1OX7YRtt4223sba5/aumTM9ptrkGmfz0mi9otv1T/1Y31WDqlVV"
    "q4fqvLLKynW5IqfksGyTjbJcFsp06Sk/y4eiS3SIZhEpnMVNoVlliXEEH9Cc4gznucAlrnKNu9zj"
    "Po94wnPe8I73fOQTX/nOD37yi7844IQrbnjghT8BRBJFLPEkkU4W2RRTQillVNJDH/0Ythsrf5A2"
    "ojiOf9Wz51m1pi0N4tRBkC7SCqIVAuGKIVyHGqFQg3KQoZKIAUl07dh9y1G40maqQwYHsbWbIIVm"
    "dKxb49LqVDu+fjhDPGwGh09+735/3/s+78yac3ISRAe1blqqsO6TZQ5lgwM8mQPZ4EC/MuZCWfDA"
    "hwIMKkWfNLiQgSx44EMBArOj0Hygvlt0iPo/SoML0QSsBzklOllFCMyuQnoNkNW67IP1oQBFc9qe"
    "9BEFq3jGlaJDGlzIQFZjqDOqRewrPUKjh8rDCmqugk+sAGvEiuSUsOvYDWJl8jahgt7bUCMWoErI"
    "ruqsrWjmdrTPC4XYflXMCd4zbZkfIoL2CdndvJ2aXqI/tc+qhykJunpk+1CAS88imuehpLvCg4J9"
    "7CdFB3TVC/a7TBTl6Ppd77RE50O9x+7BPlhaIBsVmNbSFvQqS00VLOWoXIb85XmILeAnUz38ci7x"
    "TDU6YTfwVOCBLO7YBgeGmZiECZiEx+aYHX6SC1niHvjc1pppqogtk8ME1bCBWWXHL1Vn3SDfotuJ"
    "kjABk3AHz7mSMAGTkAIXsvTwIMdNLYHPuow/YH6IGg3OfZ+dHskGB673noIU2S54pkmXUfnYEv4y"
    "1OgYmLd0e6M66wZ5fE+I9Ee/NjgQEAux4/F3qPs0uruQ4bwe5KjJ655W6OxTU8KuY8vYKvuP/mao"
    "q0FgNpjyWnXWDXJGmXCmJLSVYcIvPTF/Nc16BmZhPjrbaefdQSFtQlUJ3ULvBBVnZB6T2VSAjiE+"
    "RxY3ZYMDkeKxdzAwz9nJM+pRgfpWVD9HxlN0n2dvg3F9umYErEP8fWReyAYHRq7fNrVNTZM3A7Os"
    "6UH9rqrYbSr28O3D7f/0jr9NZao3oWKoghFZPNngQOyrFv/OdKqoUIBKIeteBSgfcsJhxd+CFLE0"
    "uMBk5TXQmV66uj28FkrY4MAskTn0nsdefRcCjSnEa8vi2QYH2iq0o6Maurp/mDK/0eoLWSd0/UbX"
    "AbruiBOj0QEafdXwjSrK7CNeNXKjqjUlrlfG/qMOyZKwd6FHnwXm6B/q1wYDAAAAeNpVzIFGg2EY"
    "xfHf+35faz6ZMMmQRQIZAkOQMhCiARuaUWKKBBRUS4Gqil1B99MdLR6w4Jz/c87jSKj0TOXD3lFf"
    "ZzK6udSwJh3s99sq5nOFbEktOEtKJcRFYfnsejTWXdTJxfnI7j+9Gk/sIBGaQ5PSr1NdlRJJXbIh"
    "a6qiHcpmQZuCZG2Dhe9WeLai5k42cCs7kSTHC39DpT3bWhqx963w4yX4S7CsoeZTXN7DpwrrVtV9"
    "iNybyL2GP8TCvUdPntWQbakUQU0dSVNCIUnaotGKtLXQzEIHf5eoL74AAAB42mNgZuphnMDAysDA"
    "1MUUwcDA4A2hGeMYjBhtgKLcXMxMQMDNApRjZ0ACod7hfgwODAxKosx5//UYGFi4GS0UGBgmg+SY"
    "BJg2ACkFBmYA0+gJgQB42nXLM6CVDQAG4OfgR7b13ZNt27Zt227Ptm3btu262MfGXFN4MT4II4KM"
    "IkLIKBruhHICURmRSkmVzfA5VDrUNnwt/Cr8JsgYZA9yB7GgQFA2qBLUC/bExeIWxi2OpY9l+vwZ"
    "pBIopYoNX1WbnypDkDXI+V2VCSr/pkKfP6AVfM7Lp+yfkn9KRvwG4ifEj4/fFT8lvnF8hvdH39d4"
    "X/3doXd7hUApNPOE0AIgNOf7/5aINTZZ55x7Htlstz2WumyV/dbbaqUtbrruhg0eikoplTTSySyL"
    "rLLJLY9ATF75FVdSKaWVUVYllVVRVXU7LbPLa9skqqGBhhprqpXW2mirsy666q6HXgYZYqhhRhhp"
    "nPEmmGiK7V7a4bbT1jrjgrMueuWJBE9Nd9AdBzyT5IVbZpvjnbseW+69WWY4ZL55Ftjof//4V3L/"
    "SSaF1DJJL4OMcskuh5zSyqewAgoqqpCriqionPIqqKaE4eqoqZZ6aqurvkZaaqa5Fjppr4OOmuip"
    "n976GKCva/oba5TRxphksMmKGWifvY457ugXugeAvwABAAH//wAPeNqdfAlAU1f29703gbBps5CE"
    "JRCSFxIIOyGERSEgyE5BRBQQxAWs+27VKi5YrbhMa/fFdbpv1Kk6VuYbdaxY7b63/9KO/X/Txc78"
    "2/nsOjaP79z7XuCxufwDLyTv3fs76z3n3PMSkA+CB/6RdCMZ8kX+KAjdgpDJpDLJXCaFyuXQq7DJ"
    "hn/kg/CP/3mGfy7ymXHP8Lvx5GdIN/9WXwJP+vow7/mgDxEUgJAMky6kQIGAYOMUnMakiXbYOKKP"
    "+HfEl1cxvsqn31csb2khXZ6qqz/BcGGObCWSA10l8AH0FBphJmcDCBzdeJocmCJOv1xWLC8hP2yV"
    "b/IsFUGkKMD/WKQGFJuCAyCZhAX8Zmnpxs6NnZmDOCH/t6Li7rs9hgGO5F4sQFWAJjQIaZwOrQMO"
    "KdzFBwsejBkMdbkTHh6dF2q4bBpgiZPKdo6cbmy/VyqabKl8q1QyLzevgEb1yIg4MJVOG+zLma3O"
    "tHSHr682WOdITXemWTmNVNgjbndCAhxqnV5Fj3sGsSp7xZ0Q786FEYV6tUpHj987R+A7HOjZgKIv"
    "pWezWjmzr4JLS093pOr0OkrX5ZDqhMyyuGN0MVGhFrU63Kd60JvywQxU58cGBPoH6NQW7wsJA4j0"
    "/Rs4OEO6BP27FBw2aU16k5aDw5REOMVP5i8xR57k9+qw8T8h2MQ7dOZ0eR2FeLx5322Ptzws+EUp"
    "gH3JcEIF3YHyFFp4ApGoh1PdUeVxqv5XpLjOsXyLs9HFJ+ML/3pQFxGpffApXUSE7inSFVeZ3G6S"
    "R+5Or0kkXfyPRn2Azshvgz96I0IYJfT9SHphHYUxK3FpVGFa0UKOfqORuCPv5WZNyM3Nc+e//vy+"
    "rqNHu0j3Q7vHTZxc5i6tzR+36/6Xu7peFvASGF7iyHgKhegKNie1BuPeZR1O4/B9suklCdxEbWBp"
    "VIxKaw18ZP8Qktvv91H5Vzns/op0rDAqlWUBLz8OLBCmv17SxdYVQiqlSVAaaAoU1cs/wH+I7RUl"
    "nZ0loI6neNCQ56f7xt2HYCYWZwYgHXi+yhTFJnNOH3G21qHlSrEd30ZBSrCVgrS04HtwJAXCyTP/"
    "BUBrZiLMePgjIAUCjknb/1NKavgd2M2fwus9T4hmR0QYzdacN5r4SCZhM40m/NPSuSycuIfO95XE"
    "kUEIF4U44vFIMYQ4kiaAIJmIwmKINIJIgc5DBOHHSkGECJI1oiQsdkin/43GDv5r6XwaPEQ5BK2t"
    "Aq35S7TGlZJ4/iUcxf+9FxS2at8vgs/KCPiYkfrYUCfjnGAyW7/jKvZNf688vbKqqjK9/FG8eJmu"
    "6cFnn/vby6R73MrJcc6acnd5jSNmJ7+xoOpPL714FIlc/CLYDpDgh+lBRcKu9PZe6cU+/FXSdfWq"
    "p4qOnQxPKTBWhpBD5VBNBh7hAmHnNzM9+Al6UCgcKm4WNeTu3l7BehSB9P0KI3cz2wX02w4DFA4S"
    "bMaf6/UGfIYto9rB60U7BQ7YiU7yp/b5qNcb1tkE4EZOuZRyw1Fu5NQaVb29zAQwECM9xIJqkEaF"
    "kIUpEGAFpQI2qd67Y8fetziLhetdtHbtJn+/pJiYJHyKzxV0JnMIOsMmmcZkU2g5OseA1b/8zl/d"
    "czsI3cX/g5//+8yH4cWnXj1vhzk+wJNDRVdHL27xnIHLqAsuSa77e0dgYEgYhbNOsYG47vhxwBoH"
    "9FfAWD3YDMye7uJk8BNJtMCGSePQmFTkIYUflrc/v1GO/f0u4oy58jac8GtiS74/n4jf8c9rSfwV"
    "AJfjXZ4qiQ8AZROmLoCpNOn8FxdPY9NFXMkfgcHP4xqmX2E0yz3R18k8A1jtNNXEQqpRacJ8qwe9"
    "KRHJjJhxhtBmayGYdIPmQ4flWdF4NMiSSWfOHDly+vSRotLSoqKysiLSfeyFF44dffHFo49PKXGX"
    "TGFPSCbgiSs4UoxGulFhsXv6KbL/niHYzL/TronPYlVUv8f7jk7hcmnZxp3tO8OG0mCLImYkIkju"
    "pSLGMtPAKhmd0FcPFj7oP5QIW0iJN6Qptq5G19SX5NT09reH4NOlN6qePgO7fgDcG5hXMVyqLIad"
    "qnc5FHJKQK8B4wpEbDJZ8Jkja6rTFtTPOn1kZa1zQSP/TGnAp1xycnJRWeCnJODIC8di3EsaINDF"
    "5i+tAFK2CDxGx2+GV9FG/gqSSBWObMh5bW8eXZfX8u6EoToY7uUnRrQqQRzw9gb4ug5ZEIpmpJku"
    "nBAaaG6mCUMtzQVO/H3R8i179mxZMRF/xH/3xRfYwJuxOyfHTY+c0pNPP32yLJelH3x6ipeYuKKh"
    "MkBjkF7IMaz64rSctP4iQbMzMma7H+/Fmx9v4ODRQLqy29xj3HOzP4cl+pbF6BfFIQkaregQTpXC"
    "ObQDVRx+3S0C9opw5SLcWtI1W4KX0Leerfmx4BtITU0CeAq9CczktAySP+H0kSNn6moe43+b98JJ"
    "4lNWJGidKI4ee2HF/tj9q2VHn7ttQHCR1++A17FMcl8FVP1MbMq1FZjUUlzyUUHeQ7+undSLHy+9"
    "zXnJEnb33WEWvK81hP/7VciOmS2Zakt7dDiN8nGQU14AXmOpHvVazsmSNfCnjyR6wX0c3v2ALZFQ"
    "g+LvnyFvxSfEJ7mLauZX4cd3HPzTO+mZdtf4wsmLJr14J+mef1uQPDImTBMeNlYVPbl47aoFd6Vx"
    "akNo6Fi1rb5i6XxKF7gnx9m+DmGaxcFH8Ie9X5IDBPEgZlcXjfLA2y/SfAeBeSDf/XLkj3/8U29O"
    "dnZu7/Z7792FH+HnZhVOzMQP8nMQEeay1a8ToyQaBiFER+waABK2gQ8OhZPg+aKQ/qioHo4oRsNO"
    "CaRQHfxxGKbMi8miYOhADBwOS2PfoxJIoX7Ydx2pWcQbLjWLdHjlAByNciPIjKneya+CjWBZaeBH"
    "hn1+/OcOeeeXV2ABpeHXhSrLB4T5b7Z+YBzN7GwsG09unSafduXgV7fKKz+tkZd+dhAf5qfD3LX4"
    "TnoI8+UwP4CtZmQStvgyk94B6VgWwP/YLm//9efPceBc+W2/fPHhh3gBLujq4k/SeQqYR8QqgFNh"
    "B52D8U+9/Pd8h7zj3/wVHIgf/8c/+AZEhLFMM2NFf5B5Z6iEfsDO/mmCFyi9s/mfEKZWJ38SaEVD"
    "GHNiE3gsMFPkmYNz+U/IuscfL8JnHy+ivhIJVrifGJAVJdFVxVa7QzuW0EhN47WTxmlxoWk5oQ6G"
    "JSdExFceVCotstDEyKyysdam3FdqHt0QZzYmnMV7tgZWF9iyiaG64U2Vbjnx9+eMkZZ7K6ojw4xR"
    "uhC5j3/ZVP5CtDHVbkwAYUUuPgCJ41CaWOXqbo6ZS6CX/dOux1AVrSZugCkJT74oAaVLq4ubUtED"
    "wiJrvh5jBawEuRHO5F7O2FpMRK6B1XiTzO2FpVp5PcZKWdnyv7cjd5N23AxbiQ0PXI+rd6DYuSGe"
    "RG3JwlgHKQcVjd5BuklG8Vp3biJtI6n00GTSh6gWXodpWRgbL207nbhJvYajfFR23UrqZqQg8aOX"
    "V8uuZ4WXhpdbN7y2ZK9D1LGjZJRJOytak6RNJOy4hzOdqgeDKRxwTu5lX/Y6vz0xNcF+evvmxypm"
    "rlq8HHiMjTIlUR43FhbPrQt4Id7G3ykEI/6f5swsOzdjQUlJUV1xpWGAteTk9mn2pOMifwSNB32v"
    "Bn2PZb0s0K5YMtMiSyeURKyNg8c3zF+xYv6iLNWhHnt8fPyUKcTQuf2unXVl5IOfp+SmmlJzWp1t"
    "NP5bAHEJSKwTe1mcWUtFkPTF8FsHT8+c2dp64uDmzn37Oolh8bL6pZlLGpcv2bl9+04BI4FhxA7D"
    "GN4LE1phUtjdK8n0kkTzRF1gqSnGagvasFtCZP4ShXqgAxZV5te5kdIkjO8mryZMNkmh7FAhRl7c"
    "W3WrshZRXTRk9vC7psTDo6xu513bO8f/7InDd7U5W3NAG7kMUdAt5BxWx7m0ioEFSZGtNoXTZbW5"
    "HIThMz0vsYV0Fmza39m5z72qymoIjnx8ZoIVn9s4c9Ys8m5IsLLS74HT23bt3F6xKs/PaNNUBsaG"
    "yPlTINmSzKX9NA0oWOxNSt2N0RX9Cn/+EL/C4UpNOn3Pzr2H9nVOCTyTZCeG7TtFx7mrc/vO9mmx"
    "yXRNeuWQQz1k9Oas0aH/Reu3pSPBs5w0jISEgi+se5M0A43KvphtskciI2SY4XTkXjosnxiQWZpP"
    "RiVFc4d9JDJCvrhRjXHX0NgeWvy9OAINFv1HoIBpTwq3k0tIK+wQWOyAzRwr2h1sNcTmBydGhbS2"
    "9pSWzp5OLgUqVoZEaLfxq/Fd23SttZRLn75Espssh8g0DpXSWCv2LDgzi6upYvfczJaXS/JM4xNI"
    "IZekFMJei284snv8+AhTe3N5roF7eWr9uNZx/KeW8ZZkS4ghK86WeN+6dFNKxB/5e+02iyU21jI7"
    "IlL3qM4YqX+UpOcrddmmyVMixqoaKzIn2c3ZFluuUpVssOUGhuZZGm/1NToC/2qOMrEHXx6q1xvC"
    "9fowJPSzyAy2+0eI7e9AG0JYZf1IzE1Jamzs4aKiE3t68G9c6wz+GZxjjk3m+Avkg99pDJgAMAGi"
    "fzDfkEFpPqGnp4dUbtvmOUKUnh8QFkcpWf+SXWfnhdlzYPbg/uVEuhy2AAT1fjcMRKTvv2DkMubv"
    "ATByoH/5g+DV/Ds9ghN7uhk0kvX9E2a0iJwFwglJ/zIYHJT/skfwR88xmMFofMO4FLmRefuXIdTV"
    "CoEb8CxgBsZ91JcoyqwUZFYK0RXiEROubkZYuS4tQ1CBszbAb7WbhHreE/X9EPmQ8oMdsOcV+5f4"
    "uW/+dv7LxZSI8gP+1aMTlpEP+SUIe7Ur0dsHnjhBbwSJsrErlIsJPdMfotfx1s5OsVf5PDHQ6ICk"
    "hpVaWM+CKjzJaup7TJFcvPB0eEzkLNfqWGOLkxjamgds3m975a32lAZ7Sr8HGZgH6YaDE7ngPgBp"
    "nJNBDIM8SFllT4XpAgarYJKuW78Mp3CNIiVGSnykimQYO5J8EIi0Q+rBgZTz8X6abvZ1zqQ5xrBr"
    "G6QXyMPbxJwijWZKFOaN/yNCsdA/XwrHQv5QyEERX40M0og/HLU/2OdJgYUgPwx5cIzXoAhJjB8J"
    "nIX3ZCmwENZvSAvcyFpg4fxpCSYL4yMhvgeIScBlOOJG6VYCqN4F4ZUh2xRk9f7Oye6kxoq6fZ2N"
    "eTGNRfxZ2SMhlsjIWeQ+vPvObbvCsmeU7Ny+05g6LW9ppk59Rsl/tSQzQP2KROesS5lyHd8cUbBr"
    "eedkibwjOecIPhABtfGbxMAycTzzzhGLY2k13M+KLHuvWA/v2ra2tHjZnQ89dOfSkpLFFQEv2KP5"
    "xKnTpkmKmdRUSjk1lSZPP5E+q32z2doQal+x8qUhjNKT1L5EBtVeY0bPISj85om1Ly34xv1EPiir"
    "28vKPSj7vIjDq2ntsGp6XON8AbPHPghQ9vAvtRI8C+A19XMIDgHZfbBZxJp0Ka3LMxhoCCtJiaGu"
    "zBP30zhao++FypxV6EKEw38mEegWJrFQN4ixB99rcee4ILyoK1NIRCB+0p37HYSRxCSaW6PAd/KA"
    "kxixIreB1wj9SMFRrLDAqO9IGpIH954IU4cXp2ZObJr4wNqJd1SewC5jTVp2UUPB3lXEUFMXERRg"
    "1ij9A8ILc+ZMsU3KlZvDbcHqgCDDhHEtk4R8QZaQSyJNKP21Yn3iFOuM/hdiJqBCdD/kiHMWbFvs"
    "NphTUsyGcEO0NSrK2lOxrpBcmjY7pVrto2kdN3fRdpc1JmOXLSLSZov0XIYm76xEoBje9yN+lHTR"
    "WIm1nLC79BV6dUDLBfn20SUhURkh5YapzaWT4u4lym2vWUwr/QLcFdhv24EDVFNZbB+hRBq2ixje"
    "jDxJw7e3DqmKS2mdgafwZ2jUxukscwsILNKEiNFWMxxHiLV5EqzDLNjyaCikBNEXhUk+MzMc1Btp"
    "m6Q8ekuREXiVeZFZtA0fiLUjgdNIWyEF9lYsw4BH0gE3kg5YpG2X6oCG2uEqoHaBB5lFlKzGEPum"
    "589/2KJoOQvJkj+OS2AYGyXrIsoRu6bxk+Q1Z05/WKWoOVelqD5zBlv5T2HqeZxBD4GKHKjcT5Ss"
    "a8qxrqmN9TMV5P5vZsvn9F48fnmyfPJnrzzxBA75dedOD+MM6vBZAk05yEhLL5fIId6wen5ealXZ"
    "2Hc/nKOYfra7ebl6dQnQPIibeSqQMJfpKVj0FfUQiHemQxs1YTAM8xRP9SAwmReL2VI/YEsyBPD2"
    "BwofXDQYT7Rk3WDuMOWJ6ImS9Wcd0J/VsDsKid96PJ+/i/9n27Y8XLwtB+j5wbgmtpsJRRGj7Wj0"
    "Yj2OTVlqS5Suvr6noGD29B1QnQ/b3eztr9YJw24WsEdD1gxD7RyO6TGychUQg/B9+BlAlHaSIWmK"
    "faghbShOCNb9vbTQ2YEBfmMJUUVqrCn+rpK1rtZJBp02YiNuqlM448Os5FKKa13AWIILsUKh1cRM"
    "S0xRK9WasUqZb4LzFb06MlQT7uXibnLpmpVd7Ny5DfVz59a73Xl55FJtdXUtPaoLzAXwy2LVOBar"
    "1EKsEup3aaiKaEzrESNVTLLsBHl/cKSKhVW67Pr30fH3W7YcPLRly6G0+Pi0NLs9jXQff/754/TY"
    "VtUwq7GqqnFW463Az20s4r+EgsBfwF1ouktPh6xHlnh+O3x4whM5Ex5++GHsWiHPjfV8C+NTYPx8"
    "oG8WP/EFIvgqTDATdqrwkz64q4afXZ2XNbUiLhwneM6lJCXXF2fFxSWkHcEP/IF0O5pyspqK0wzB"
    "Tyc7a+z24sxxEUZ7mj3Yb+yC9UDJDpIuBUqsTulPRiwk0U98gMKHJiSOeQF+fE1uRnxmrvzuXS0d"
    "7q65c23GkkyjLSk2LvnJvPW1pDu1Ni2tRiVXT8udujitPkM7qZGLXhfNmRLjo0LTpqR678p1AG0d"
    "q9kUDkEn4MFAw8Te4HsnLU05Z3QH1M6Y8X/4l9LnRZ0l2x95JHVP/O02/om9u3bdV/n5IkCyMSm6"
    "2L19BWWPVSiS+4mMd6Bh05i0v/jF5Mcu2jRx4+S9j3VlOBwuV6rVpiL7IvBnxHcu0QevX5i/IHfD"
    "glhXZkJiZqhOpsObnvF6xWrSzepMVi14zcAISryESBoI+O37jyQnJjkjqiyFi92PbXtg790PJTpS"
    "k5IdjiTSvWaxwubIc2WFhaU0T1i24fEXXu3itziSkhwpSUlO9gk6hJhkgTQqgsHT1C52L6hvy+cr"
    "Z/PHSAE+z/Od2duxYuVzDUjm9VzGo0Nq037uXE7W6xjcOR/E8QNri+x2l2vf9u2PpLvs9olryuJS"
    "HLGx6WlxNmeq3e50xZDu5Aa3MydSbizKbJk7tyWzyCiPzHG6G5K3Rdus0dFWWzR/Oc5mi6MHq/f6"
    "uZKsJ4d3KTFLDevm4y9AVesHay+5X3NUVUO0t61fcRhF4nF4OfmErjhMV5xTXHF4Of/s/Pnxi2Li"
    "8YONjScLZdYQ/q8wXonH4zvJJbYP9y44x6gLjmuyZjh8Y1/ld0QZw91J1ghDhHklng2hviCDy7BH"
    "ycJaI6JSQ3VJJthEhBpDg3z88sqAyi3YhXcDFTujIl1s11prQC46whora57eNHNFQUFYcLI1OMwY"
    "bohaGFedQS65k40pAfJAZ7QzPz9tTIpLqyvVaTWGMM0tRkckiN9XCdVfMft0NFJgBz6CH57Bzwki"
    "5z0ZNDtaYbfyFruqRLAsfWCERqoxy/XVIWeIIV7NkqmjqIfRxJv69Z50LW0JnL0rcmYdiTNvzNCy"
    "mCGcHs6NcV7a5mC7b0Zu7h2fcRO1GwUuNvZzQR5MqTUU6d+aWls7LWlrPtWJAShfIH8BOyWigpuy"
    "lQaYRCPzlXwNK0YznvH5IaySv1zTuB4XE2XzEAF8mOYuipqzo3SUP7Jdh0eGYYtQ+hr7MC71/Zqd"
    "MAu2IVzbtGmtnMUQPqvcYDKHh3NmQxhnMhjMlrChmra7M6Msah+13ZyVk5NltsNLS1Smu1qn1+vo"
    "8USYPiQ0NEQfBuzSnZnsPdEGxWgymjF4t3Qjdrh5CdOYjWaOZCKzYKKr15FZYrK0CaOa7Jmb0IRk"
    "HUSjXFSG6gRryhQ5ZPRE5zJp5Tcvvy8T8riPTB8XXlybUOua0bY82mSKtpjCQgPxXA3OxJ/ciNHJ"
    "lFwyJqg035ZnLc8LZSNuGYvHfN363A0L7oMyQe5nmdy3oFjkRHkI6UFuNQ08IAvn/N+IeJFJ6K69"
    "pyLvY3wH3nxD0qQ8UsNN2lfY5vqvG7cbRs04H78ufKII6xV6hU3PucAwNpfe5lDgx5KWLEmaEzQ9"
    "aI73BVlfleaoLlq7tqjakVZVtHYNxG6+722sJ3+nsVsP+5TH9q85kCxT/s72ZEXoOzDYIXrNBcm0"
    "6K/fHT9Oz09Fx/Gj+KrQCxH9Q8z52FoaH+/9xVfjJe9Y5wimq4hScp8AjvHvv/8+Lj5/nv9zTw/t"
    "tPSVYBXqQb4IgTwcDHhqwaTq948f7wFLUQTZc3BV7Oc74DI7GM6a99e+38MeQIu2XyJJl0AL9mAy"
    "BYxpdX2feejcz/gVfuLPJ07QUX0zYJSUI9irTTj3qas9E9edOMH706EwLrjvJ9LOKgwj63EoHHAA"
    "ewrGIjscCnr4wBvSvjRs3p3RK6OXW263zN5gWLA5fm3C4vjbE/mvl0WswD8vXrfwGXgsXLf4HDy+"
    "W4ewoBkmFxJkYTJEg9LSWZ1ulVTq1D9B2948CZ1OTlQ/VSfevMJtTuQiwp+NjDJxlsg8/GdMJq6v"
    "nHkOiubp423j7aG6sLHa1BBbZESiISJ2stpfoR7jbk7zFDCNJPbVkFxyC82PgkYYSaEFl2ZzDDI4"
    "4wGGXDgXNJhYuZcHPOXEiW1DKXnZCB+jpb32bLwbn2CfvQ4EipwNAPXs+cXCpMPPFiQdxrv37N27"
    "Bw7qfZl4N/qMjRbHPucdAcoSvIfZM0C0JxiIKfQ26kXMzzB1pcG+r6B9igNr9vf7PurbjH/sO0Wv"
    "aWk9/OOGnBx6PhL8Be4Kst22QuHLaVNhVTq0LFuAMZxs55buADNoSIDPjBk+AaS0IXNyarTZOTmz"
    "gbTHvtbm33bBPjMr/Yoh/NYIw/fpWTMpbgzgtgm4amFnrIVcI3TtUl0u2BabbTbAd3RPdpqjUwGr"
    "dACfXMpK/94QcWu44QrA2S8AiddiZwJqPqDWACr1bRXUVyqT9tIy/nvQ0FpPRZtsU9vgMXq2czSp"
    "8pctw6oDbeRPbb+3wwgXjJgFI8aAzNQRRHeDkiOmtDT79ilNTVNuJ1uvzpv/W2Pj5bXrLjfCHDPM"
    "qRTmqFkM5Zi32hw/0NHZMA+mXF639nJj42/z511tFDpNZ2WXcSXVuRN0Lrt8dscO8Tz+ceA8/lE8"
    "b4PzVjyTxSc4b0N9Z/ft6+vrP8+hr+hrRNCLSLjDtJrt2pmfRXM2ulrZM16258kn9+zAq9if1W+8"
    "/vobcNB4BTOavTM0eljsNhN7fp0O3IHXsT9EycbDAVzByNU4j80RaeA8Lyy7HgTX89l1EfERCQjQ"
    "jO8rxReBY1+qOzECin86m4uKXtlBn44de/HxU3DQXSMuw+dJlzBeA5EBSJqEP//9SkNzEY5nz/9h"
    "E+BAlAbMudg/ZxQauMxLBGE6A33FZnhpfDUAC9eT4fpldt2Lt0fEYPOpVOgrJhWSEGJysM+t/IUs"
    "IT8iwwifW4HhgrvRpPY/m4WPqmxZ6LdUsaqjY5ViqR+ZsaiVfUSlbUnAjh1BO+5Y1xl01w6QshBV"
    "kVtJA+JYLmCBi2ZJ4faNwuaFdemFWzgu/aAb83qNXq/NGJelq4izl4dkjs/ShYTosnIz9RUxsWXB"
    "WQX830pK0zOKizPwF9oKe2x5KB0bFqKDkaEldns5HRscEqLOKsiqysqqqs7MrAZJC0HSVpA0XpDU"
    "Kr0dwEQddkOAyX3p9hM4TrwnsK4VZJ+xYeCuwNJmqoXZNZUGvfe+QMNUxV07AhqqJbcGJk/223GX"
    "+L2bFaSb7RH12kQC5RxNZpBF4JlShqiuZQHeRtt8cIB6SGq+PMoV5Z6qe+dr/NXb+rpceCevLp/Y"
    "uSSkrb6+jfvbKtKtuZsEBaYlT9ep/aYnpwWNIbtCE+bXTU+e3r4EYZo3yQagGylksoHuBpBlvSdG"
    "S/hA0orsHnNIiHlGSzAO8/zkbmraBLk3vSnLYAgxm0Ma2jft3bupvb5xOfUswu6mdyF9f14GaECi"
    "3Ht7yBvuC3vxwmsXXwy/t6X9q3nyeZ+sxxeBr0uX4Okf8KDZYArsYqsGdrHPSHexmO5wyCSiZPfs"
    "RQqsxzvpXMe5cx24FJ7hVxh5jkzCpd6oBEv9XEcHnC9AhFSRsQwBvFAo1Fx6/OTTTU891fQ0e8Z+"
    "wiv2jGSAdQtg/e6tdjBQ9AFMH/iLA7bwR4mS//MWvGbLlqMdHUe3bEEEZtTCjJNiPcPGMh48PxAl"
    "dnV0fCnw0neFVBM9XY3RPs7oaKcPqfZcwW38Q2TMXy7s3tKx5yK9jwSjqoRRGh9ttDNa+y1u81wh"
    "Y7B8y+4Ley7uQUTUywHg7pbBmsFAV9QOfwxoX+44dgx+eR0wwGL3SbIQP4QiBt9P9dU6pTdU051a"
    "sjC1ND4i3WZLN8aXpgqvrRmR8Bpr7RYVPCx2spkMvKToqehh0ogvsxjsNEFGw2f4JcT+8NFH+C7U"
    "19ffvzWjr7JoPGxHCMYmwn7gJdLNZBH6W9LeLNvyEcnNyOF9W+E8Lpg2rampvr4J48ML+eY9ERHG"
    "7GyyTDxpFN52N9fWNDfX1DZ7CsiLnmqyJCkmKiapLqqOv+y9Uu49BRIBb6n4LOlh306D6KvX2qAN"
    "n3hae2rnBnyy6NVXi+I85eTlISP1Nqce+tEureL70zs37Dz1JgwjL3vK44peRaymnU/eBnnHo4mi"
    "pOzu8YiN+FRalAxsgsXOPR075NOiIX923BpfERXmjt+dtbg+XKuNuA/f1jJ1cYTKdM+GP9y7aWtU"
    "vT5sWuS+584+rnTaw22k+8SpmWvTnCERy7Jz9MH6MLVW7ptZkFO4P7Jo1sGHT558qUszJj9Q+fp7"
    "l97hkw0hNlOIGaQsA1vdDrwneaNJP18OrZdBWixww/uSRHF/1Uslhe4JsZFzNxhthWX343F37X/6"
    "hRdyM+MyS+5pgzJ5SlqoMTaFM0ZBRzk2adqZdROWrF3SOK5OLVdWJqfXs87pwr5m8o24+1Jx7CeR"
    "MALg+E9snLcxs9mVNSsbHyYuTwz52BODD5Dslqzs2VlrQPfpfcVkDvDvQkVDJRCTwUCdPfQ7Ky5R"
    "DhhLd4XsAkRrvH1V1dG48MjE8fkF9XkZXHnV6pycQafMZXBq4a01/kqFkT2T7ohCV4Bep1aHcqGh"
    "iWXpzrKQtInjK0xDT5frHUVwmt8RGu0wyxWyUPEvxJl4yCc/gyS3QITPHL4jHEvZpOxTNtlHqJmg"
    "w7/1jX853Nh4uK3tUEPDobbaDQUFG2pr2wsL22tb5rdbuUqrzWZbN7d53sKF80h306FZsw43Nx+e"
    "NetQk7u4o65ua3Hx1rq6juLKxlqLfYY1wRFjqa1fMG/eAoTkgzjMQhOuy6Okp63TawX+rMIXqBTe"
    "O+ijcjtvQmyY2RQYHBGflBhs1mz9cjqn1OmU3DWYrs1KtKcG+vinWQyxPqFB5hhL3D34sRf1apUe"
    "EaTGZtk97HsrEZJvFwHfwtdOmeuoWJ5TYe3GLXgrXu9P5KWzS+UkYOXL2T5ZL5BS/mMc09rKf3yH"
    "vWEM///wmDH19jvw7q++4pfROJCK/4CbmH7CabXu1c3wLv4PhbGxhTGxBbExhbFh0dGhYZboMNIN"
    "p+AXTsHvtOjQUHaBrpCKvgT0GvmQZkIahirueE/29O91lGJlXyK6wK4IOxOVDI7KO+64A1fRr9J4"
    "PqfPgODC1aSRVZXs7jtszfGbWzr+cHHPRVwNTYNm/iClk437UB+7l0trT4e+a6XyCMF9H8oRodfw"
    "u+yav3hV3z+kwzvuXRhK93akCo+X4DzW3nia0Fu+cC2pLwFzyEbvzMqH/08BqNA46T8Q0OQEWiX/"
    "LWB9AcJ9vaQALwd03/5PLv5b+NK18DkBRPr+SUrxDPE+cv8nFYPhW9bCbWJauwGH6SKHNkA4foCc"
    "biRVm+RbKf/+ZDouJKdhPsv8/ngcmT57NvtkBMnDweI3HJB6lG83vD/kX2LIwob9EwxaJ50nE3EH"
    "8BB+7U9C4Y7R/9fFCJ9zovxLHino/wMbubOFAAAAAAEAAAABAYlPqIK/Xw889QAHA+gAAAAAzsRO"
    "dwAAAADVq0Uz/xj+9QaoA70AAAAHAAIAAAAAAAB42mNgZGBgzvuvx8DAtuu/xH85thVAEVRwHwCE"
    "JwYiAHjahdABRENRFMbx770t1RpVZotqTVWr2qpCqS3USiwNSQJCIBQAASAAQkAACCAQCAABCEIC"
    "wjARIdDtf547WKbHzzn3nnPvve+GH4q+YB+IJZRoq+4+iVUUvSqC8FnVP26pbaqIanClQ8B9E7sR"
    "p56xGhH03qtsY6/YVl3jzTOicSLK5xDt14p6P2s6iHF0GnoHOTPbDv0WNzDxH/6li9iBMu9Xgede"
    "0UAdL816mFaF/cuMvfZ70zfi7wHOeqT/VDnyCvkQcb0VdfGWIo9bDqCgFHNdJrhW0vg1MzjDEmaR"
    "Qd7PF32coD+LPvTqztW425Q37GPOxzXOOgnS7of/3Q2+dEzcQJmaxQUT3ihl89xtEvP0lYK01qzP"
    "1jIWb5vFNLa8VYyxj6xOb974d7S9e5CkVsBMFNORRYvUZP/C2TtEk8EoQl24I+a3vO2WvOLzPJbt"
    "3bgDdwbCd6Vil9qLHeic2kosp0LkQQO81zJn76PG2tVgUaUwqRJ3yWrBvbmGMurWunuSfgFFe600"
    "AHjaLcEDAKRAAADAjMv+2rhv27Zt27Zt27Zt27Zt29YMgiDx/s+B1EYGIsuQEyiDFkabo/PQY5iA"
    "JcFKYg2wAdhi7Cj2BPuBJ8fz4iXxenh3fAK+BD+I38ZfEzSRkihA9COWEddIicxNtiKXkV+olFQF"
    "qge1jDpHyzSkc9GN6DH0VvoO/YExmTRMIaYR04PZzXJsJXY++zJWOraZY7k0XDluBLeRe80Dvhjf"
    "i1/H3xdooaUwSpgrrBT2CdeFD2JMTCjmFIuK1cVR4hrxswSk/FIbaYZ0UPopF5QHyqvkSwqqeEpF"
    "ZZSyRjmrfFMTq+XVHupodbV6VH2sSVomrZjWRZurPdAZPZFeSm+kT9evGoiR1mhu9DdOmawZmeXM"
    "keYM86mVyBpkPYnTMs5Tu6jd3O5qD7Tn2Rvs/fYV+7mDOqmdbE4HZ6VzwDnvPHU+AxKkBtVAC9AT"
    "TAZrwU5wFFwEd8E313QTuBncEm4jt7c72p3trvr9qhffa+DN8U54b3zUN33oZ/PL+438rv5wf7F/"
    "yX/kvw1yBxWCpsHhMBYmDkeEN6McUctoarQo2hadjK5HbyEKIUwL88GysBYcANfCrb8AJyqCYgAA"
    "AHjaY2BkYGB4zpDIwM5gxMAM4iEAiA8AJyQBiwB42o3Qg3FlARQG4G/tLSCjO1zbjG2bz7zPM+km"
    "laSUVJAegjuxh4e/8FDSHbfuPsLmrfsH9S1Ntg/q257bOqjv+G/joL7rtcZBfU+ThYP6vpe+HtTP"
    "fUVaTU3Jbx98UBVTkVFSU/VeVUbee6GKlA+GdRnQqiImLaMh1CZvVUzOO2MSUurRpGJKQiXCCBUF"
    "Pnnvo4++n0EITmAEZzCOf/6Y1G/akD83VXCmu5y1XahkPfKeklYT+OyjT34ITEhLCK5UPaIilJUQ"
    "U4tu62rSwiiBwMujpKsHWadkoou6Ne/FhApRwgVFGWvqqt6ZsK4k4cOlnl/tAlJMVqsAAAB42mzB"
    "A4wWYAAA0Pddf7Yu267Ltm37sm0t203Ztm1zmfOyMa9m9p4o4O8RMf7nLSFKlDhyu+GaHvboaa8l"
    "8sgrVj7v5dfLdTfdUkBBhRR22x133VNEUcVCHMWV0FuM+x7o46Gl9tmvpM9KKa2Mssp55LG+niiv"
    "gooq+aiyWvoZYKD+BhtkvdrqGKKuD+oZargRhqmvgYYaeWqk0cYYpbEmmoaIZpobq4VxJphovA0m"
    "OaClL1pprY252mpnsqmmmaK9Djrq5JOTOjvvgjXWhrhSSyOtaOmkl0FGmWQO8UL8kMBpv/z2JyQM"
    "iULikERSVV0yWxbJ7RKxSTwp5bRRXIlklUoNXXRTRTWJJXHIQSlCUjvsdNY5Vxx2xFHHXA7JzHBG"
    "/JDcTKtCCsl89c1x2eWQzXLdbQ4pJQipQmq5JDTHLPPNs8B0Xb1TPaQJaS30xjOL1PTCa89DdKRJ"
    "60aNIo1ih4yM/KthGrAYiGJg7avUfizvUX0VSb+Pv8zGmJlvVroe1Gx5Ohd9dtpTX1Bf9hEYU0I6"
    "OXLSMJrtkKtQzSPLAgNaSt7xQn3WunqD+bJYzNckuu7ejcHo//2ivzBC56fAO9ax7InwGk2c43fv"
    "UCpwKcx2mxM="
)
FONT = io.BytesIO(base64.b64decode(_FONT_B64))


VIOLET = "#a78bfa"
VIOLET_D = "#7c5cf0"
INK = "#f4f0ff"
MUTE = "#9a93b8"
HAIR = "#2c2446"
EMER = "#34d399"
EMER_HI = "#6ee7b7"
GOLD = "#f2c94c"

# ── the two real assets, embedded ──────────────────────────────────────────
# Baked in as literals so this file is the only input the build needs.
_PNG = "data:image/png;base64,"
_GAUNTLET_B64 = (
    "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"
)
_DOOM_B64 = (
    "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"
    "TkSuQmCC"
)
GAUNTLET = _PNG + _GAUNTLET_B64
DOOM = _PNG + _DOOM_B64

# ── the clock: seconds, never fractions ────────────────────────────────────
def k(sec):
    return min(0.9995, max(0.0, sec / T))

S_SNAP = 3.00
S_DOOM0 = 3.33
S_LAND = 4.08          # Doom standing
S_LIT = 4.53           # restore wave starts
S_DATA = 5.40          # numbers return
S_HOLD = 19.20         # Doom begins to withdraw
S_BACK = 19.36         # emerald drains

K_SNAP = k(S_SNAP)
K_DOOM0 = k(S_DOOM0)
K_UP = k(S_LAND)
K_LIT = k(S_LIT)
K_DATA = k(S_DATA)
K_HOLD = k(S_HOLD)
K_BACK = k(S_BACK)

# wave travel times (seconds across the whole grid)
COLLAPSE_SPAN = 1.70
RESTORE_SPAN = 1.55
DRAIN_SPAN = 0.32

# ── layout ─────────────────────────────────────────────────────────────────
GX, GY = 88, 406                # grid origin (gutter on the left, ticks above)
CELL, CGAP = 12, 2
GRID_W = WEEKS * (CELL + CGAP) - CGAP
GRID_H = 7 * (CELL + CGAP)
GBX, GBY = 916, 92              # gauntlet box
GBW, GBH = 232, 428
SNAPX, SNAPY = 1005, 120        # the fingertip
DX, DY = 862, 196               # doom box
DSZ = 276
LEG_X, LEG_Y = 56, 524
OUTLINE = "#2c2350"


def heat(n, mx):
    if n <= 0:
        return "#1b1533"
    f = n / mx
    if f <= 0.25:
        return "#372a68"
    if f <= 0.5:
        return "#523aa6"
    if f <= 0.75:
        return "#7a56dd"
    return VIOLET


def eheat(n, mx):
    if n <= 0:
        return "#123029"
    f = n / mx
    if f <= 0.25:
        return "#1b5c41"
    if f <= 0.5:
        return "#218a5b"
    if f <= 0.75:
        return "#2cb87c"
    return EMER_HI


def word(text, x, y, size, fill, t0=-1, reveal=0.030, drop=9, spacing=0.10):
    """Per-letter paths. `reveal` and `t0` are in seconds."""
    d, w = text_paths(FONT, text, size, spacing)
    if t0 < 0:
        return f'<g transform="translate({x},{y})"><path d="{d}" fill="{fill}"/></g>', w
    out, cx, t = [], 0.0, t0
    for ch in text:
        if ch == " ":
            cx += size * (0.30 + spacing)
            continue
        gd, gw = text_paths(FONT, ch, size, spacing)
        a, b = k(t), k(t + reveal)
        out.append(
            f'<g transform="translate({x + cx:.1f},{y})">'
            f'<g><animateTransform attributeName="transform" type="translate" '
            f'values="0 {drop};0 {drop};0 0;0 0" '
            f'keyTimes="0;{a:.4f};{b:.4f};1" dur="{T}s" repeatCount="indefinite"/>'
            f'<path d="{gd}" fill="{fill}"/></g></g>')
        cx += gw
        t = t + reveal + 0.055
    return "".join(out), cx


def label(text, x, y, size=14, fill=INK, track=0.11, anchor=None):
    return (f'<text x="{x}" y="{y}" font-family="Archivo Black, sans-serif" font-size="{size}" '
            f'fill="{fill}" letter-spacing="{size * track:.2f}"'
            + (f' text-anchor="{anchor}"' if anchor else "") + f'>{text}</text>')


GATE = (f'<animate attributeName="opacity" values="1;1;0;0;1;1" '
        f'keyTimes="0;{K_SNAP + 0.002:.4f};{K_DOOM0:.4f};'
        f'{K_DATA:.4f};{k(S_DATA + 0.16):.4f};1" dur="{T}s" '
        f'repeatCount="indefinite"/>')


# ── header ─────────────────────────────────────────────────────────────────
def head():
    o = []
    d, w = text_paths(FONT, "04", 50, 0.06)
    o.append(f'<g transform="translate(56,80)"><path d="{d}" fill="url(#numG)"/></g>')
    o.append(f'<rect x="{56 + w + 20:.1f}" y="36" width="2.4" height="46" '
             f'fill="{VIOLET}" opacity="0.7"/>')
    t, tw = word("THE KICK", 56 + w + 42, 78, 26, INK, t0=0.10, reveal=0.15, drop=11)
    o.append(t)
    o.append(label(f"VERIFIED  {STATS['verified']}", 56, 114, 14, VIOLET, 0.10))
    o.append(label(f"{STATS['public_repos']} REPOS  ·  {STATS['stars']} STARS",
                   318, 114, 14, MUTE, 0.10))
    o.append(f'<line x1="56" y1="132" x2="900" y2="132" stroke="{HAIR}" stroke-width="1"/>')
    return "".join(o)


# ── data block ─────────────────────────────────────────────────────────────
def stats_block():
    o = []
    items = [
        (STATS["total_contributions"], "CONTRIBUTIONS", "last 12 months"),
        (STATS["total_commits"], "COMMITS", f"{STATS['public_repos']} public repos"),
        (STATS["followers"], "FOLLOWERS", f"{STATS['stars']} stars"),
    ]
    for i, (v, lab, sub) in enumerate(items):
        x = 56 + i * 272
        d, w = text_paths(FONT, str(v), 66, 0.04)
        o.append(f'<g opacity="1">{GATE}'
                 f'<g transform="translate({x},226)"><path d="{d}" fill="url(#numG)"/></g>'
                 f'</g>')
        o.append(f'<g opacity="1">{GATE}'
                 + label(lab, x, 256, 17, INK, 0.09)
                 + label(sub, x, 277, 13, MUTE, 0.06)
                 + f'<rect x="{x}" y="290" width="204" height="2" fill="{VIOLET}" '
                   f'opacity="0.24"/></g>')

    chips = [(STATS["current_streak"], "DAY STREAK"),
             (STATS["longest_streak"], "LONGEST"),
             (STATS["active_days"], "ACTIVE DAYS"),
             (STATS["total_prs"], "PULL REQS")]
    y = 342
    for i, (v, lab) in enumerate(chips):
        x = 56 + i * 168
        d, w = text_paths(FONT, str(v), 44, 0.04)
        o.append(f'<g opacity="1">{GATE}'
                 f'<g transform="translate({x},{y})"><path d="{d}" fill="{INK}"/></g>'
                 + label(lab, x, y + 26, 14, MUTE, 0.10) + f'</g>')
        if i < len(chips) - 1:
            o.append(f'<g opacity="1">{GATE}'
                     f'<rect x="{x + 140}" y="{y - 36}" width="1.4" height="62" '
                     f'fill="{HAIR}"/></g>')
    # the live streak dot
    o.append(f'<g opacity="1">{GATE}'
             f'<circle cx="{56 + 96}" cy="{y - 40}" r="4.6" fill="{VIOLET}">'
             f'<animate attributeName="opacity" values="0.25;1;0.25" '
             f'keyTimes="0;0.5;1" dur="1.7s" repeatCount="indefinite"/></circle></g>')
    return "".join(o)


# ── calendar furniture ─────────────────────────────────────────────────────
def calendar():
    """Month ticks and weekday gutter, placed where GitHub places them: a tick
    only where a month genuinely begins, three day labels down the left."""
    o = []
    prev = None
    for wk in range(WEEKS):
        if wk * 7 >= len(DAYS):
            break
        d = START + datetime.timedelta(days=wk * 7)
        if d.month != prev:
            if wk < WEEKS - 3:          # a tick in the last columns would clip
                o.append(f'<text x="{GX + wk * (CELL + CGAP)}" y="{GY - 10}" '
                         f'font-family="Archivo Black, sans-serif" font-size="15" fill="{MUTE}" '
                         f'letter-spacing="0.6">{d.strftime("%b").upper()}</text>')
            prev = d.month
    for dy, lab in ((1, "MON"), (3, "WED"), (5, "FRI")):
        o.append(f'<text x="{GX - 14}" y="{GY + dy * (CELL + CGAP) + CELL - 1}" '
                 f'font-family="Archivo Black, sans-serif" font-size="13" fill="{MUTE}" '
                 f'letter-spacing="0.4" text-anchor="end">{lab}</text>')
    return "".join(o)


# ── contribution grid ──────────────────────────────────────────────────────
def grid():
    """The data is what gets dusted and revived. Each cell shrinks to nothing
    with a gold spark as the collapse wave passes, then grows back emerald
    behind the restore wave. Scaling is about each cell's own centre, so the
    wave reads as matter coming apart rather than a fade."""
    mx = max(DAYS) or 1
    out = []
    for i, n in enumerate(DAYS):
        wk, dy = divmod(i, 7)
        if wk >= WEEKS:
            break
        x = GX + wk * (CELL + CGAP)
        y = GY + dy * (CELL + CGAP)
        c = heat(n, mx)
        e = eheat(n, mx)
        base_o = 1 if n else 0.9
        frac = wk / (WEEKS - 1)

        s_out = S_SNAP + 0.15 + frac * COLLAPSE_SPAN + dy * 0.020
        s_spark = s_out + 0.05
        s_dead = s_out + 0.18
        s_lit = S_LIT + frac * RESTORE_SPAN + dy * 0.014
        s_lit2 = s_lit + 0.16
        s_over = s_lit2 + 0.10
        s_back = S_BACK + (1 - frac) * DRAIN_SPAN
        s_back2 = s_back + 0.12

        out.append(
            f'<g transform="translate({x + CELL / 2:.1f},{y + CELL / 2:.1f})"><g>'
            f'<animateTransform attributeName="transform" type="scale" '
            f'values="1 1;1 1;1.18 1.18;0.12 0.12;0.12 0.12;1.1 1.1;1 1;1 1" '
            f'keyTimes="0;{k(s_out):.4f};{k(s_spark):.4f};{k(s_dead):.4f};'
            f'{k(s_lit):.4f};{k(s_lit2):.4f};{k(s_over):.4f};1" dur="{T}s" '
            f'repeatCount="indefinite"/>'
            f'<rect x="{-CELL / 2}" y="{-CELL / 2}" width="{CELL}" height="{CELL}" '
            f'rx="2.5" fill="{c}" stroke="{OUTLINE if not n else "none"}" '
            f'stroke-width="0.8">'
            f'<animate attributeName="fill" '
            f'values="{c};{c};#ffe9a8;{e};{e};{c};{c}" '
            f'keyTimes="0;{k(s_out):.4f};{k(s_spark):.4f};{k(s_dead):.4f};'
            f'{k(s_back):.4f};{k(s_back2):.4f};1" dur="{T}s" '
            f'repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" '
            f'values="{base_o};{base_o};1;0.05;0.05;{base_o};{base_o}" '
            f'keyTimes="0;{k(s_out):.4f};{k(s_spark):.4f};{k(s_dead):.4f};'
            f'{k(s_lit):.4f};{k(s_lit2):.4f};1" dur="{T}s" '
            f'repeatCount="indefinite"/>'
            f'</rect></g></g>')
    return "".join(out)


def sweeps():
    """Two travelling lines: gold where the data collapses, emerald where it is
    restored. They are what makes the wave read as a single event."""
    o = []
    a0 = S_SNAP + 0.15
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;1;0.9;0;0" keyTimes="0;{k(a0 - 0.06):.4f};'
             f'{k(a0):.4f};{k(a0 + COLLAPSE_SPAN - 0.06):.4f};'
             f'{k(a0 + COLLAPSE_SPAN):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="0" y="{GY - 10}" width="4" height="{GRID_H + 20}" '
             f'fill="url(#edgeG)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 0;0 0;{GRID_W:.0f} 0;{GRID_W:.0f} 0" '
             f'keyTimes="0;{k(a0):.4f};{k(a0 + COLLAPSE_SPAN):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/></rect></g>')
    b0 = S_LIT
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;1;0.9;0;0" keyTimes="0;{k(b0 - 0.06):.4f};'
             f'{k(b0):.4f};{k(b0 + RESTORE_SPAN - 0.06):.4f};'
             f'{k(b0 + RESTORE_SPAN):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="0" y="{GY - 10}" width="4" height="{GRID_H + 20}" '
             f'fill="url(#edgeE)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 0;0 0;{GRID_W:.0f} 0;{GRID_W:.0f} 0" '
             f'keyTimes="0;{k(b0):.4f};{k(b0 + RESTORE_SPAN):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/></rect></g>')
    # a slow emerald shimmer while Doom holds the grid
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.55;0.35;0.55;0;0" keyTimes="0;{k(6.4):.4f};'
             f'{k(6.9):.4f};{k(9.5):.4f};{k(12.0):.4f};{k(14.4):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="0" y="{GY - 6}" width="170" height="{GRID_H + 12}" '
             f'fill="url(#sweepG)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="{GX - 170} 0;{GX + GRID_W} 0" keyTimes="0;1" dur="3.4s" '
             f'begin="6.9s" repeatCount="1"/></rect></g>')
    return "".join(o)


def legends():
    """One legend under the grid. It swaps state with the panel: violet before
    the snap, emerald while Doom holds."""
    o = []
    ramp = [heat(1, 4), heat(2, 4), heat(3, 4), heat(4, 4)]
    ramp_e = [eheat(1, 4), eheat(2, 4), eheat(3, 4), eheat(4, 4)]
    y, ox = LEG_Y, LEG_X
    fade_a = (f'<animate attributeName="opacity" values="1;1;0;0;1;1" '
              f'keyTimes="0;{K_SNAP + 0.002:.4f};{K_DOOM0 - 0.004:.4f};'
              f'{K_BACK + 0.006:.4f};{K_BACK + 0.020:.4f};1" dur="{T}s" '
              f'repeatCount="indefinite"/>')
    fade_b = (f'<animate attributeName="opacity" values="0;0;1;1;0;0" '
              f'keyTimes="0;{K_LIT - 0.005:.4f};{K_LIT + 0.014:.4f};'
              f'{K_HOLD - 0.004:.4f};{K_BACK + 0.004:.4f};1" dur="{T}s" '
              f'repeatCount="indefinite"/>')

    o.append(f'<g opacity="1">{fade_a}')
    for i, c in enumerate(ramp):
        o.append(f'<rect x="{ox + i * 17}" y="{y - 12}" width="13" height="13" '
                 f'rx="3" fill="{c}"/>')
    o.append(label("BEFORE THE SNAP", ox + 84, y, 15, VIOLET, 0.10))
    o.append(label("·", ox + 272, y, 15, MUTE, 0.10))
    o.append(label("EVERY CELL IS ONE DAY", ox + 292, y, 15, MUTE, 0.10))
    o.append('</g>')

    o.append(f'<g opacity="0">{fade_b}')
    for i, c in enumerate(ramp_e):
        o.append(f'<rect x="{ox + i * 17}" y="{y - 12}" width="13" height="13" '
                 f'rx="3" fill="{c}"/>')
    o.append(label("AFTER DOOM", ox + 84, y, 15, EMER_HI, 0.10))
    o.append(label("·", ox + 220, y, 15, MUTE, 0.10))
    o.append(label("DATA RESTORED", ox + 240, y, 15, MUTE, 0.10))
    o.append('</g>')
    return "".join(o)


# ── the gauntlet ───────────────────────────────────────────────────────────
def gauntlet():
    cx = GBX + GBW / 2
    o = [f'<g opacity="1">'
         f'<animate attributeName="opacity" values="1;1;0.6;0;0;0;1;1" '
         f'keyTimes="0;{k(S_SNAP + 0.16):.4f};{k(S_SNAP + 0.22):.4f};'
         f'{k(S_SNAP + 0.45):.4f};{k(19.62):.4f};{k(19.70):.4f};'
         f'{k(19.86):.4f};1" dur="{T}s" repeatCount="indefinite"/>']
    # violet ground glow, breathing
    o.append(f'<ellipse cx="{cx}" cy="{GBY + GBH - 12}" rx="112" ry="20" fill="{VIOLET}" '
             f'opacity="0.10"><animate attributeName="opacity" values="0.06;0.15;0.06" '
             f'keyTimes="0;0.5;1" dur="4.6s" repeatCount="indefinite"/></ellipse>')
    # slow hover drift, then the snap motion
    o.append(f'<g><animateTransform attributeName="transform" type="translate" '
             f'values="0 0;2 -7;0 0;-2 -5;0 0" keyTimes="0;0.25;0.5;0.75;1" '
             f'dur="11s" repeatCount="indefinite"/>')
    # charge: draw back, then lunge past the fingertips
    o.append(f'<g><animateTransform attributeName="transform" type="translate" '
             f'values="0 0;0 0;6 10;-16 -24;-9 -30;-2 -8;0 0;0 0" '
             f'keyTimes="0;{k(S_SNAP - 0.22):.4f};{k(S_SNAP - 0.09):.4f};'
             f'{k(S_SNAP + 0.03):.4f};{k(S_SNAP + 0.18):.4f};'
             f'{k(S_SNAP + 0.39):.4f};{k(S_SNAP + 0.66):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>')
    # two ghost copies read as the lunge being fast rather than floaty
    for kk, (gx, gy, op) in enumerate([(-10, -16, 0.22), (-20, -30, 0.10)]):
        o.append(f'<use href="#gImg" opacity="0">'
                 f'<animate attributeName="opacity" '
                 f'values="0;0;{op};0;0" keyTimes="0;{k(S_SNAP - 0.06):.4f};'
                 f'{k(S_SNAP + 0.03):.4f};{k(S_SNAP + 0.39):.4f};1" '
                 f'dur="{T}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" '
                 f'values="{gx} {gy};{gx} {gy}" keyTimes="0;1" dur="1s" '
                 f'repeatCount="indefinite"/></use>')
    o.append('<use href="#gImg"/>')
    o.append('</g></g></g>')
    o.append(snap_fx())
    return "".join(o)


def snap_fx():
    """The snap. Not a sparkle: a charge that builds, a white-hot core, a lens
    streak across the panel, two shockwaves and dust thrown off the fingers."""
    o = []
    cx, cy = SNAPX, SNAPY
    s = S_SNAP

    # 1. the charge, building for ~0.6 s before release
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0.25;0.95;0;0" keyTimes="0;{k(s - 0.62):.4f};'
             f'{k(s - 0.10):.4f};{k(s + 0.06):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="8" fill="url(#chargeG)">'
             f'<animate attributeName="r" values="8;34" keyTimes="0;1" '
             f'dur="0.60s" begin="{s - 0.60:.2f}s" repeatCount="1"/></circle></g>')

    # 2. white-hot core
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;1;1;0;0" keyTimes="0;{k(s + 0.02):.4f};'
             f'{k(s + 0.07):.4f};{k(s + 0.16):.4f};{k(s + 0.34):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="40" fill="url(#coreG)"/></g>')

    # 3. lens streak: horizontal through the point, then a short vertical
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.85;0.5;0;0" keyTimes="0;{k(s + 0.03):.4f};'
             f'{k(s + 0.08):.4f};{k(s + 0.14):.4f};{k(s + 0.46):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="{cx - 470}" y="{cy - 1.4}" width="940" height="2.8" '
             f'fill="url(#streakG)"/>'
             f'<rect x="{cx - 2}" y="{cy - 96}" width="4" height="192" '
             f'fill="url(#streakV)"/></g>')

    # 4. gold wavefront
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.95;0;0" keyTimes="0;{k(s + 0.05):.4f};'
             f'{k(s + 0.11):.4f};{k(s + 0.72):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="0" fill="none" stroke="{GOLD}" '
             f'stroke-width="3.4"><animate attributeName="r" values="0;380" '
             f'keyTimes="0;1" dur="1.15s" begin="{s:.2f}s" repeatCount="1"/>'
             f'</circle></g>')

    # 5. violet pressure ring
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.55;0;0" keyTimes="0;{k(s + 0.11):.4f};'
             f'{k(s + 0.16):.4f};{k(s + 0.95):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx}" cy="{cy}" r="0" fill="none" stroke="{VIOLET}" '
             f'stroke-width="1.5"><animate attributeName="r" values="0;470" '
             f'keyTimes="0;1" dur="1.55s" begin="{s + 0.06:.2f}s" '
             f'repeatCount="1"/></circle></g>')

    # 6. whole-panel flash
    o.append(f'<rect width="{W}" height="{H}" fill="#c9b6ff" opacity="0">'
             f'<animate attributeName="opacity" values="0;0;0.11;0;0" '
             f'keyTimes="0;{k(s + 0.03):.4f};{k(s + 0.07):.4f};'
             f'{k(s + 0.22):.4f};1" dur="{T}s" repeatCount="indefinite"/></rect>')

    # 7. dust thrown off the fingers
    for j in range(40):
        a = (j / 40) * math.tau + 0.35
        r = 90 + (j * 37 % 15) * 15
        dx, dyy = math.cos(a) * r, math.sin(a) * r * 0.62 - 20
        b = s + 0.05 + (j % 7) * 0.024
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{1.2 + (j % 4) * 0.75:.1f}" '
                 f'fill="{GOLD if j % 5 == 0 else VIOLET}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;0.95;0;0" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.03):.4f};{k(b + 0.38):.4f};1" '
                 f'dur="{T}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" '
                 f'values="0 0;0 0;{dx * 0.12:.1f} {dyy * 0.12:.1f};'
                 f'{dx:.1f} {dyy:.1f};{dx:.1f} {dyy:.1f}" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.05):.4f};{k(b + 0.38):.4f};1" '
                 f'dur="{T}s" repeatCount="indefinite"/></circle>')
    return "".join(o)


# ── Doom ───────────────────────────────────────────────────────────────────
def doom():
    cx = DX + DSZ / 2
    s, land = S_DOOM0, S_LAND
    o = []
    o.append(f'<g opacity="0">'
             f'<animate attributeName="opacity" values="0;0;1;1;0;0" '
             f'keyTimes="0;{k(s):.4f};{k(s + 0.09):.4f};{k(S_HOLD):.4f};'
             f'{k(S_HOLD + 0.18):.4f};1" dur="{T}s" repeatCount="indefinite"/>')

    # 1. panel-wide shockwave the moment he lands
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.5;0;0" keyTimes="0;{k(land - 0.14):.4f};'
             f'{k(land):.4f};{k(land + 0.56):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<circle cx="{cx:.0f}" cy="{DY + DSZ * 0.55:.0f}" r="10" fill="none" '
             f'stroke="{EMER_HI}" stroke-width="1.6">'
             f'<animate attributeName="r" values="10;900" keyTimes="0;1" '
             f'dur="1.6s" begin="{land:.2f}s" repeatCount="1"/></circle></g>')

    # 1b. the arrival itself: an emerald flash across the whole panel
    o.append(f'<rect width="{W}" height="{H}" fill="{EMER_HI}" opacity="0">'
             f'<animate attributeName="opacity" values="0;0;0.13;0;0" '
             f'keyTimes="0;{k(land - 0.07):.4f};{k(land):.4f};'
             f'{k(land + 0.16):.4f};1" dur="{T}s" repeatCount="indefinite"/></rect>')

    # 1c. landing streak: the same lens-flare language as the snap, in green
    by = DY + DSZ * 0.58
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.8;0.4;0;0" keyTimes="0;{k(land - 0.05):.4f};'
             f'{k(land):.4f};{k(land + 0.12):.4f};{k(land + 0.52):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<rect x="{cx - 460:.0f}" y="{by - 1.3:.0f}" width="920" height="2.6" '
             f'fill="url(#streakE)"/>'
             f'<rect x="{cx - 2:.0f}" y="{by - 120:.0f}" width="4" height="240" '
             f'fill="url(#streakEV)"/></g>')

    # 2. the beam: a tapered column of green light behind him
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.25;0.55;0.34;0.5;0;0" keyTimes="0;{k(s):.4f};'
             f'{k(s + 0.24):.4f};{k(land):.4f};{k(land + 1.2):.4f};'
             f'{k(S_HOLD - 0.24):.4f};{k(S_HOLD + 0.24):.4f};1" '
             f'dur="{T}s" repeatCount="indefinite"/>'
             f'<path d="M{cx - 26:.0f} {DY + 20:.0f} L{cx + 26:.0f} {DY + 20:.0f} '
             f'L{cx + 128:.0f} {H - 60:.0f} L{cx - 128:.0f} {H - 60:.0f} Z" '
             f'fill="url(#beamG)"/></g>')

    # 3. floor ring at his feet
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.8;0.4;0.8;0;0" keyTimes="0;{k(land - 0.07):.4f};'
             f'{k(land + 0.05):.4f};{k(land + 0.72):.4f};'
             f'{k(S_HOLD - 0.24):.4f};{k(S_HOLD + 0.24):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ - 10:.0f}" rx="0" ry="0" '
             f'fill="none" stroke="{EMER}" stroke-width="2">'
             f'<animate attributeName="rx" values="0;148" keyTimes="0;1" dur="1.2s" '
             f'begin="{land:.2f}s" repeatCount="1"/>'
             f'<animate attributeName="ry" values="0;30" keyTimes="0;1" dur="1.2s" '
             f'begin="{land:.2f}s" repeatCount="1"/></ellipse>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ - 10:.0f}" rx="112" ry="22" '
             f'fill="url(#floorG)"/></g>')

    # 4. aura, breathing
    o.append(f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ * 0.52:.0f}" rx="204" ry="196" '
             f'fill="url(#auraG)"><animate attributeName="rx" values="194;220;194" '
             f'keyTimes="0;0.5;1" dur="4.4s" repeatCount="indefinite"/>'
             f'<animate attributeName="ry" values="184;206;184" keyTimes="0;0.5;1" '
             f'dur="5.2s" repeatCount="indefinite"/></ellipse>')

    # 5. the portrait, rising with a settle
    o.append(f'<g><animateTransform attributeName="transform" type="translate" '
             f'values="0 84;0 84;0 -12;0 0;0 0;0 84;0 84" '
             f'keyTimes="0;{k(s):.4f};{k(land - 0.18):.4f};{k(land + 0.24):.4f};'
             f'{k(S_HOLD):.4f};{k(S_HOLD + 0.18):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<use href="#dImg"/>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ * 0.34:.0f}" '
             f'rx="{DSZ * 0.30:.0f}" ry="{DSZ * 0.26:.0f}" fill="url(#washHi)"/>'
             f'<ellipse cx="{cx:.0f}" cy="{DY + DSZ * 0.62:.0f}" '
             f'rx="{DSZ * 0.40:.0f}" ry="{DSZ * 0.34:.0f}" fill="url(#washLo)"/></g>')

    # 6. activation scan down the hood
    o.append(f'<g opacity="0"><animate attributeName="opacity" '
             f'values="0;0;0.95;0;0" keyTimes="0;{k(land - 0.05):.4f};'
             f'{k(land + 0.05):.4f};{k(land + 0.46):.4f};1" dur="{T}s" '
             f'repeatCount="indefinite"/>'
             f'<ellipse cx="{cx:.0f}" cy="0" rx="{DSZ * 0.46:.0f}" ry="15" '
             f'fill="url(#scanG)">'
             f'<animateTransform attributeName="transform" type="translate" '
             f'values="0 {DY + 16};0 {DY + DSZ - 18}" keyTimes="0;1" dur="0.85s" '
             f'begin="{land + 0.05:.2f}s" repeatCount="1"/></ellipse></g>')

    # 7. emerald motes rising out of the floor for as long as he holds
    for j, (ox, oy) in enumerate([(38, 244), (100, 258), (176, 240), (226, 252),
                                  (62, 222), (146, 216)]):
        bx, by2 = DX + ox, DY + oy
        b = land + 0.15 + j * 0.06
        o.append(f'<circle cx="{bx}" cy="{by2}" r="{1.7 + (j % 3) * 0.5:.1f}" '
                 f'fill="{EMER_HI}" opacity="0">'
                 f'<animate attributeName="opacity" '
                 f'values="0;0;0.9;0.6;0.9;0;0" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.18):.4f};'
                 f'{k(S_HOLD - 0.9):.4f};{k(S_HOLD - 0.45):.4f};'
                 f'{k(S_HOLD):.4f};1" dur="{T}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" '
                 f'values="0 0;0 0;0 -20;0 -76;0 -114;0 -142;0 -142" '
                 f'keyTimes="0;{k(b):.4f};{k(b + 0.6):.4f};'
                 f'{k(S_HOLD - 0.9):.4f};{k(S_HOLD - 0.45):.4f};'
                 f'{k(S_HOLD):.4f};1" dur="{T}s" repeatCount="indefinite"/></circle>')
    o.append('</g>')
    return "".join(o)


DOC = f'''<svg xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"
  aria-label="Section 04, The Kick: {STATS['total_contributions']} contributions, {STATS['total_commits']} commits, {STATS['current_streak']} day streak">
  <title>04 \u00b7 THE KICK</title>
  <defs>
    <linearGradient id="bgK" x1="0" y1="0" x2="0.6" y2="1">
      <stop offset="0%" stop-color="#150f26"/>
      <stop offset="55%" stop-color="#0e0a1a"/>
      <stop offset="100%" stop-color="#080610"/>
    </linearGradient>
    <linearGradient id="numG" x1="0" y1="0" x2="0.25" y2="1">
      <stop offset="0%" stop-color="#f4efff"/>
      <stop offset="52%" stop-color="#c2acff"/>
      <stop offset="100%" stop-color="{VIOLET_D}"/>
    </linearGradient>
    <radialGradient id="coreG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#fffdf4" stop-opacity="1"/>
      <stop offset="24%" stop-color="{GOLD}" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="chargeG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#fffdf4" stop-opacity="0.95"/>
      <stop offset="34%" stop-color="{GOLD}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="streakG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
      <stop offset="42%" stop-color="#fff8e2" stop-opacity="0.5"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="58%" stop-color="#fff8e2" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="streakV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
      <stop offset="50%" stop-color="#fff8e2" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="streakE" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0"/>
      <stop offset="44%" stop-color="{EMER_HI}" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#eafff6" stop-opacity="0.85"/>
      <stop offset="56%" stop-color="{EMER_HI}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="streakEV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{EMER_HI}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="auraG" cx="0.5" cy="0.55" r="0.5">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0.32"/>
      <stop offset="48%" stop-color="{EMER}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="washHi" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.26"/>
      <stop offset="55%" stop-color="{EMER}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="washLo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER}" stop-opacity="0.24"/>
      <stop offset="55%" stop-color="{EMER}" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="beamG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.32"/>
      <stop offset="55%" stop-color="{EMER}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="floorG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="scanG" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0.55"/>
      <stop offset="42%" stop-color="{EMER}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{EMER}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sweepG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{EMER_HI}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{EMER_HI}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="edgeG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{GOLD}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="edgeE" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{EMER_HI}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{EMER_HI}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{EMER_HI}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="vigK" cx="0.5" cy="0.45" r="0.82">
      <stop offset="52%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0.55"/>
    </radialGradient>
    <g id="gImg"><image href="{GAUNTLET}"
      x="{GBX}" y="{GBY}" width="{GBW}" height="{GBH}"
      preserveAspectRatio="xMidYMax meet"/></g>
    <g id="dImg"><image href="{DOOM}" x="{DX}" y="{DY}"
      width="{DSZ}" height="{DSZ}" preserveAspectRatio="xMidYMax meet"/></g>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#bgK)"/>
  {head()}
  {stats_block()}
  {calendar()}
  {grid()}
  {sweeps()}
  {legends()}
  {gauntlet()}
  {doom()}
  <rect width="{W}" height="{H}" fill="url(#vigK)" pointer-events="none"/>
</svg>
'''

if __name__ == "__main__":
    out = os.path.join(ASSETS, "body-04.svg")
    open(out, "w").write(DOC)
    import xml.etree.ElementTree as ET
    ET.parse(out)
    print(f"wrote {len(DOC) / 1024:.1f} KB -> {out}  VALID")
