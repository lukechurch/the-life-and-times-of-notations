A hidden dependency occurs when one entity A is dependent on another one, B, but the relationship is not fully visible. Thus changing B may have unexpected repercussions. This is what happens when some items depend on others, but the visibility is poor.

Spreadsheets are a standard example of hidden dependencies. As noted under ‘Visibility’, cells contain two types of information, the value and the formula, but only the value is immediately visible. Any cell may draw its data from any other cell, and you can’t discover merely by looking at the number in the cell where its data comes from. If the cell is supposed be a total, have the right cells been added, or has anything been missed? Modern spreadsheet systems are easier to audit than they used to be, but the fact remains that spreadsheets are notorious for their bugs.

If there are relationships that aren’t apparent in the notation, it can be very difficult to find things. A common question with computer based notations is “why is the computer doing that”, there is often no visible indication in the interface or the notation as to why, especially in systems that involve combinations of local and global behaviours like styles in presentation packages.

*From the draft of* Notations: Their Lives and Times *by Thomas Green and Luke Church (June 2024), Part 1, “The Full CDs Framework”.*
