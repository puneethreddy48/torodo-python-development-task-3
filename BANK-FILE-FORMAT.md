# NSB-BULK v1 · Bulk credit upload file

Nirjhari Sahakari Bank (fictional) accepts one text file per payment run. The bank's system rejects the **whole file** if a single line is wrong. Read every rule.

## General rules

- Plain ASCII text. No byte order mark.
- Every line is **exactly 80 characters**, followed by CRLF (`\r\n`). The last line also ends with CRLF.
- Numbers are right-aligned and padded with zeros on the left. Text is left-aligned and padded with spaces on the right.
- Amounts are in **paise** (rupees × 100), with no decimal point. ₹3,819.00 is `000000381900` in a 12-digit field.
- One header line, then one detail line per bank payment, then one trailer line.

## Header line (`H`)

| Position | Length | Content |
| --- | --- | --- |
| 1 | 1 | `H` |
| 2–9 | 8 | Payment date, `YYYYMMDD` |
| 10–25 | 16 | The co-operative's debit account: `0004012000172635` |
| 26–41 | 16 | Batch reference: `DVPAY` + the cycle ID without hyphens, for example `DVPAY202611C2`, padded with spaces |
| 42–80 | 39 | Spaces |

## Detail line (`D`)

| Position | Length | Content |
| --- | --- | --- |
| 1 | 1 | `D` |
| 2–6 | 5 | Sequence number, starting at `00001` |
| 7–22 | 16 | Beneficiary account number (cleaned), zero-padded on the left |
| 23–33 | 11 | IFSC (cleaned, upper case) |
| 34–45 | 12 | Amount paid, in paise |
| 46–75 | 30 | Beneficiary name (see below) |
| 76–80 | 5 | Grower code, for example `G0042` |

Detail lines are sorted by centre ID, then grower code. Only growers whose payment mode is `bank` appear.

### Beneficiary name

1. Start with `display_name` and change it to upper case.
2. Replace every character that is not `A`–`Z`, `0`–`9` or a space with a space.
3. Turn runs of spaces into one space, and remove spaces at both ends.
4. If nothing is left, use `MEMBER ` followed by the grower code, for example `MEMBER G0042`.
5. Cut it to 30 characters, then pad it with spaces to 30 characters.

Examples: `Jacinta D'Souza` → `JACINTA D SOUZA`; `K. R. Palanisamy` → `K R PALANISAMY`.

## Trailer line (`T`)

| Position | Length | Content |
| --- | --- | --- |
| 1 | 1 | `T` |
| 2–6 | 5 | Number of detail lines |
| 7–21 | 15 | Total of all detail amounts, in paise |
| 22–80 | 59 | Spaces |

## Payment date

By default the payment date is **3 days after the last day of the cycle**. For `2026-11-C2` that is 23 November 2026, so the header starts `H20261123`. The command-line tool may let the user choose another date.
