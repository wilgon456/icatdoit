# Community evidence

A post shows that someone reported something. It does not show that it is
true or common. Use it for experience, complaints and workarounds, and take
specifications, prices and limits from primary sources.

## Where to look

| Source | Route |
| --- | --- |
| Hacker News | `https://hn.algolia.com/api/v1/search?query=<words>&tags=story`, then `/api/v1/items/<id>` for the comments. `tags=comment` finds experience told under unrelated stories; use two or three words and `numericFilters=created_at_i%3E<unix time>` |
| GitHub issues | `gh search issues "<words>" --repo <owner>/<repo>`, sorted by reactions or comments. It does not cover discussions |
| GitHub discussions | The GraphQL search below |
| Product forums | Many run Discourse: `<forum>/search.json?q=<words>`, then `<forum>/t/<id>.json?print=true`. Without `print`, a long topic loads only its first 20 posts; compare `posts_count` with the posts you got |
| Reddit | Scripts and built-in web tools are refused, so go straight to the user's browser tool when one is available. To find threads, use `https://hn.algolia.com/api/v1/search?query=reddit.com/r/<sub>&restrictSearchableAttributes=url` or links in other sources. Without a browser, try one dated archive copy, then report Reddit as unread |
| Reviews and Korean communities | Web search with the product's Korean name plus `후기`, `단점` or `불편`; store reviews for apps |

```bash
gh api graphql -f q='repo:<owner>/<repo> <words>' -f query='query($q:String!){search(type:DISCUSSION,query:$q,first:20){discussionCount nodes{... on Discussion{title url createdAt upvoteCount comments{totalCount}}}}}'
```

When a page is blocked, try another source or a dated archive copy
(`https://web.archive.org/web/<year>/<url>`), and cite the copy with its date.
Archives also store block pages, so check the copy the same way. Say which source you could not read. An empty or
blocked search is not evidence that nobody complained.

## Reading it

- Read the thread, not only its title and top comment. Look at the replies
  that disagree.
- Note the date and version. Old complaints may be fixed.
- Set aside posts by the maker, affiliates and copied lists. Say when a
  source has something to sell.
- Stars, downloads and votes measure attention. Keep them apart from
  accounts by people who used the thing.
- Report the range: what several independent users agree on, what one person
  said, and what nobody covered. Give the number of accounts you read.
