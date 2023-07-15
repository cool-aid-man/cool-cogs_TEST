# Audio Help

Play audio through voice channels.

# queue
 - Usage: `,queue [page] `
 - Checks: `bot_can_react and server_only`

List the songs in the queue.

Extended Arg Info
> ### page: int = 1
> ```
> A number without decimal places.
> ```
## queue cleanself
 - Usage: `,queue cleanself `

Removes all tracks you requested from the queue.

## queue search
 - Usage: `,queue search <search_words> `

Search the queue.

Extended Arg Info
> ### search_words: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## queue shuffle
 - Usage: `,queue shuffle `
 - Cooldown: `1 per 30.0 seconds`

Shuffles the queue.

## queue clear
 - Usage: `,queue clear `

Clears the queue.

## queue clean
 - Usage: `,queue clean `

Removes songs from the queue if the requester is not in the voice channel.

# playlist
 - Usage: `,playlist `
 - Checks: `bot_can_react and server_only`

Playlist configuration options.<br/><br/>Scope info:<br/>​ ​ ​ ​ **Global**:<br/>​ ​ ​ ​ ​ ​ ​ ​ Visible to all users of this bot.<br/>​ ​ ​ ​ ​ ​ ​ ​ Only editable by bot owner.<br/>​ ​ ​ ​ **Guild**:<br/>​ ​ ​ ​ ​ ​ ​ ​ Visible to all users in this server.<br/>​ ​ ​ ​ ​ ​ ​ ​ Editable by bot owner, server owner, server admins, server mods, DJ role and playlist creator.<br/>​ ​ ​ ​ **User**:<br/>​ ​ ​ ​ ​ ​ ​ ​ Visible to all bot users, if --author is passed.<br/>​ ​ ​ ​ ​ ​ ​ ​ Editable by bot owner and the playlist creator.

## playlist copy
 - Usage: `,playlist copy <playlist_matches> [scope_data] `
 - Cooldown: `1 per 150.0 seconds`

Copy a playlist from one scope to another.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist copy playlist_name_OR_id [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --from-scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --from-author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --from-server [server] **Only the bot owner can use this**<br/><br/>​ ​ ​ ​ ​ ​ ​ ​ --to-scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --to-author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --to-server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist copy MyGuildPlaylist --from-scope Guild --to-scope Global`<br/>​ ​ ​ ​ `,playlist copy MyGlobalPlaylist --from-scope Global --to-author Draper#6666 --to-scope User`<br/>​ ​ ​ ​ `,playlist copy MyPersonalPlaylist --from-scope user --to-author Draper#6666 --to-scope Guild --to-server Red - Discord Bot`

## playlist list
 - Usage: `,playlist list [scope_data] `
 - Cooldown: `1 per 15.0 seconds`

List saved playlists.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist list [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist list`<br/>​ ​ ​ ​ `,playlist list --scope Global`<br/>​ ​ ​ ​ `,playlist list --scope User`

## playlist update
 - Usage: `,playlist update <playlist_matches> [scope_data] `
 - Cooldown: `1 per 60.0 seconds`

Updates all tracks in a playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist update playlist_name_OR_id [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist update MyGuildPlaylist`<br/>​ ​ ​ ​ `,playlist update MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist update MyPersonalPlaylist --scope User`

## playlist info
 - Usage: `,playlist info <playlist_matches> [scope_data] `
 - Cooldown: `1 per 10.0 seconds`

Retrieve information from a saved playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist info playlist_name_OR_id [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist info MyGuildPlaylist`<br/>​ ​ ​ ​ `,playlist info MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist info MyPersonalPlaylist --scope User`

## playlist start
 - Usage: `,playlist start <playlist_matches> [scope_data] `
 - Aliases: `play`
 - Cooldown: `1 per 30.0 seconds`

Load a playlist into the queue.<br/><br/>**Usage**:<br/>​ ​ ​ ​` ,playlist start playlist_name_OR_id [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist start MyGuildPlaylist`<br/>​ ​ ​ ​ `,playlist start MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist start MyPersonalPlaylist --scope User`

## playlist download
 - Usage: `,playlist download <playlist_matches> [v2=False] [scope_data] `
 - Restricted to: `BOT_OWNER`
 - Cooldown: `1 per 30.0 seconds`

Download a copy of a playlist.<br/><br/>These files can be used with the `,playlist upload` command.<br/>Red v2-compatible playlists can be generated by passing True<br/>for the v2 variable.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist download playlist_name_OR_id [v2=True_OR_False] [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist download MyGuildPlaylist True`<br/>​ ​ ​ ​ `,playlist download MyGlobalPlaylist False --scope Global`<br/>​ ​ ​ ​ `,playlist download MyPersonalPlaylist --scope User`

Extended Arg Info
> ### v2: Optional[bool] = False
> ```
> Can be 1, 0, true, false, t, f
> ```
## playlist save
 - Usage: `,playlist save <playlist_name> <playlist_url> [scope_data] `
 - Cooldown: `1 per 60.0 seconds`

Save a playlist from a url.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist save name url [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist save MyGuildPlaylist https://www.youtube.com/playlist?list=PLx0sYbCqOb8Q_CLZC2BdBSKEEB59BOPUM`<br/>​ ​ ​ ​ `,playlist save MyGlobalPlaylist https://www.youtube.com/playlist?list=PLx0sYbCqOb8Q_CLZC2BdBSKEEB59BOPUM --scope Global`<br/>​ ​ ​ ​ `,playlist save MyPersonalPlaylist https://open.spotify.com/playlist/1RyeIbyFeIJVnNzlGr5KkR --scope User`

Extended Arg Info
> ### playlist_name: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
> ### playlist_url: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## playlist queue
 - Usage: `,playlist queue <playlist_name> [scope_data] `
 - Cooldown: `1 per 300.0 seconds`

Save the queue to a playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist queue playlist_name [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist queue MyGuildPlaylist`<br/>​ ​ ​ ​ `,playlist queue MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist queue MyPersonalPlaylist --scope User`

Extended Arg Info
> ### playlist_name: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## playlist rename
 - Usage: `,playlist rename <playlist_matches> <new_name> [scope_data] `
 - Cooldown: `1 per 60.0 seconds`

Rename an existing playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist rename playlist_name_OR_id new_name [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist rename MyGuildPlaylist RenamedGuildPlaylist`<br/>​ ​ ​ ​ `,playlist rename MyGlobalPlaylist RenamedGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist rename MyPersonalPlaylist RenamedPersonalPlaylist --scope User`

Extended Arg Info
> ### new_name: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## playlist dedupe
 - Usage: `,playlist dedupe <playlist_matches> [scope_data] `
 - Cooldown: `1 per 30.0 seconds`

Remove duplicate tracks from a saved playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist dedupe playlist_name_OR_id [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist dedupe MyGuildPlaylist`<br/>​ ​ ​ ​ `,playlist dedupe MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist dedupe MyPersonalPlaylist --scope User`

## playlist remove
 - Usage: `,playlist remove <playlist_matches> <url> [scope_data] `

Remove a track from a playlist by url.<br/><br/> **Usage**:<br/>​ ​ ​ ​ `,playlist remove playlist_name_OR_id url [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist remove MyGuildPlaylist https://www.youtube.com/watch?v=MN3x-kAbgFU`<br/>​ ​ ​ ​ `,playlist remove MyGlobalPlaylist https://www.youtube.com/watch?v=MN3x-kAbgFU --scope Global`<br/>​ ​ ​ ​ `,playlist remove MyPersonalPlaylist https://www.youtube.com/watch?v=MN3x-kAbgFU --scope User`

Extended Arg Info
> ### url: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## playlist upload
 - Usage: `,playlist upload [scope_data] `
 - Restricted to: `BOT_OWNER`

Uploads a playlist file as a playlist for the bot.<br/><br/>V2 and old V3 playlist will be slow.<br/>V3 Playlist made with `,playlist download` will load a lot faster.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist upload [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist upload`<br/>​ ​ ​ ​ `,playlist upload --scope Global`<br/>​ ​ ​ ​ `,playlist upload --scope User`

## playlist delete
 - Usage: `,playlist delete <playlist_matches> [scope_data] `
 - Aliases: `del`

Delete a saved playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist delete playlist_name_OR_id [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist delete MyGuildPlaylist`<br/>​ ​ ​ ​ `,playlist delete MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist delete MyPersonalPlaylist --scope User`

## playlist append
 - Usage: `,playlist append <playlist_matches> <query> [scope_data] `

Add a track URL, playlist link, or quick search to a playlist.<br/><br/>The track(s) will be appended to the end of the playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist append playlist_name_OR_id track_name_OR_url [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist append MyGuildPlaylist Hello by Adele`<br/>​ ​ ​ ​ `,playlist append MyGlobalPlaylist Hello by Adele --scope Global`<br/>​ ​ ​ ​ `,playlist append MyGlobalPlaylist Hello by Adele --scope Global --Author Draper#6666`

## playlist create
 - Usage: `,playlist create <playlist_name> [scope_data] `

Create an empty playlist.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,playlist create playlist_name [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>​ ​ ​ ​ Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,playlist create MyGuildPlaylist`<br/>​ ​ ​ ​ `,playlist create MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,playlist create MyPersonalPlaylist --scope User`

Extended Arg Info
> ### playlist_name: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
# play
 - Usage: `,play <query> `
 - Checks: `server_only`

Play the specified track or search for a close match.<br/><br/>To play a local track, the query should be `<parentfolder>\<filename>`.<br/>If you are the bot owner, use `,audioset info` to display your localtracks path.

Extended Arg Info
> ### query: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
# bumpplay
 - Usage: `,bumpplay [play_now=False] <query> `
 - Checks: `server_only`

Force play a URL or search for a track.

Extended Arg Info
> ### play_now: Optional[bool] = False
> ```
> Can be 1, 0, true, false, t, f
> ```
> ### query: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
# genre
 - Usage: `,genre `
 - Checks: `server_only`

Pick a Spotify playlist from a list of categories to start playing.

# autoplay
 - Usage: `,autoplay `
 - Restricted to: `MOD`
 - Checks: `server_only`

Starts auto play.

# search
 - Usage: `,search <query> `
 - Checks: `bot_can_react and server_only`

Pick a track with a search.<br/><br/>Use `,search list <search term>` to queue all tracks found on YouTube. Use `,search sc<br/><search term>` to search on SoundCloud instead of YouTube.

Extended Arg Info
> ### query: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
# sing
 - Usage: `,sing `
 - Checks: `server_only`

Make Red sing one of her songs.

# audiostats
 - Usage: `,audiostats `
 - Restricted to: `BOT_OWNER`
 - Checks: `bot_can_react and server_only`

Audio stats.

# percent
 - Usage: `,percent `
 - Checks: `server_only`

Queue percentage.

# local
 - Usage: `,local `
 - Checks: `bot_can_react and server_only`

Local playback commands.

## local search
 - Usage: `,local search <search_words> `

Search for songs across all localtracks folders.

Extended Arg Info
> ### search_words
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## local play
 - Usage: `,local play `

Play a local track.<br/><br/>To play a local track, either use the menu to choose a track or enter in the track path directly with the play command.<br/>To play an entire folder, use `,help local folder` for instructions.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,local play`<br/>​ ​ ​ ​ ​ ​ ​ ​ Open a menu to pick a track.<br/><br/>​ ​ ​ ​ `,play localtracks\album_folder\song_name.mp3`<br/>​ ​ ​ ​ `,play album_folder\song_name.mp3`<br/>​ ​ ​ ​ ​ ​ ​ ​ Use a direct link relative to the localtracks folder.

## local folder
 - Usage: `,local folder [folder] `
 - Aliases: `start`

Play all songs in a localtracks folder.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,local folder`<br/>​ ​ ​ ​ ​ ​ ​ ​ Open a menu to pick a folder to queue.<br/><br/>​ ​ `,local folder folder_name`<br/>​ ​ ​ ​ ​ ​ ​ ​ Queues all of the tracks inside the folder_name folder.

Extended Arg Info
> ### folder: str = None
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
# llset
 - Usage: `,llset `
 - Restricted to: `BOT_OWNER`

`Dangerous commands` Manage Lavalink node configuration settings.<br/><br/>This command block holds all commands to configure an unmanaged (user maintained) or managed (bot maintained) Lavalink node.<br/><br/>You should not mess with any command in here unless you have a valid reason to,<br/>i.e. been told by someone in the Red-Discord Bot support server to do so.<br/>All the commands in here have the potential to break the Audio cog.

## llset secured
 - Usage: `,llset secured `
 - Aliases: `wss`
 - Checks: `has_unmanaged_server`

Set the Lavalink node connection to secured.<br/><br/>This toggle sets the connection type to secured or unsecured when connecting to an unmanaged Lavalink node.

## llset password
 - Usage: `,llset password [password] `
 - Aliases: `pass and token`
 - Checks: `has_unmanaged_server`

Set the Lavalink node password.<br/><br/>This command sets the connection password which Audio will use to connect to an unmanaged Lavalink node.

Extended Arg Info
> ### password: str = 'youshallnotpass'
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## llset unmanaged
 - Usage: `,llset unmanaged `
 - Aliases: `external`

Toggle using external (unmanaged) Lavalink nodes - requires an existing Lavalink node for Audio to work, if enabled.<br/><br/>This command disables the managed Lavalink server. If you do not have another Lavalink node set up, you will be unable to use Audio while this is enabled.

## llset port
 - Usage: `,llset port [port=2333] `
 - Checks: `has_unmanaged_server`

Set the Lavalink node port.<br/><br/>This command sets the connection port which Audio will use to connect to an unmanaged Lavalink node.

Extended Arg Info
> ### port: int = 2333
> ```
> A number without decimal places.
> ```
## llset config
 - Usage: `,llset config `
 - Aliases: `conf`
 - Checks: `has_managed_server`

Configure the managed Lavalink node runtime options.<br/><br/>All settings under this group will likely cause Audio to malfunction if changed from their defaults, only change settings here if you have been advised to by support.

### llset config token
 - Usage: `,llset config token [password] `
 - Aliases: `password and pass`

Set the managed Lavalink node's connection password.<br/><br/>This is the password required for Audio to connect to the managed Lavalink node.<br/>The value by default is `youshallnotpass`.

Extended Arg Info
> ### password: str = 'youshallnotpass'
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
### llset config bind
 - Usage: `,llset config bind [host] `
 - Aliases: `host and address`

`Dangerous command` Set the managed Lavalink node's binding IP address.<br/><br/>This value by default is `localhost` which will restrict the server to only localhost apps by default, changing this will likely break the managed Lavalink node if you don't know what you are doing.

Extended Arg Info
> ### host: str = 'localhost'
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
### llset config server
 - Usage: `,llset config server `

Configure the managed node authorization and connection settings.

#### llset config server framebuffer
 - Usage: `,llset config server framebuffer [milliseconds] `
 - Aliases: `fb and frame`

`Dangerous command` Set the managed Lavalink node framebuffer size.<br/><br/>Only change this if you have been directly advised to, changing it can cause significant playback issues.

Extended Arg Info
> ### milliseconds: int = 1000
> ```
> A number without decimal places.
> ```
#### llset config server buffer
 - Usage: `,llset config server buffer [milliseconds] `
 - Aliases: `b`

`Dangerous command`  Set the managed Lavalink node JDA-NAS buffer size.<br/><br/>Only change this if you have been directly advised to, changing it can cause significant playback issues.

Extended Arg Info
> ### milliseconds: int = 400
> ```
> A number without decimal places.
> ```
### llset config source
 - Usage: `,llset config source `

`Dangerous command` Toggle audio sources on/off.<br/><br/>By default, all sources are enabled, you should only use commands here to disable a specific source if you have been advised to, disabling sources without background knowledge can cause Audio to break.

#### llset config source youtube
 - Usage: `,llset config source youtube `
 - Aliases: `yt`

`Dangerous command` Toggle YouTube source on or off (this includes Spotify).<br/><br/>This toggle controls the playback of all YouTube and Spotify related content.

#### llset config source soundcloud
 - Usage: `,llset config source soundcloud `
 - Aliases: `sc`

Toggle Soundcloud source on or off.<br/><br/>This toggle controls the playback of all SoundCloud related content.

#### llset config source local
 - Usage: `,llset config source local `

Toggle local file usage on or off.<br/><br/>This toggle controls the playback of all local track content, usually found inside the `localtracks` folder.

#### llset config source bandcamp
 - Usage: `,llset config source bandcamp `
 - Aliases: `bc`

Toggle Bandcamp source on or off.<br/><br/>This toggle controls the playback of all Bandcamp related content.

#### llset config source http
 - Usage: `,llset config source http `

Toggle HTTP direct URL usage on or off.<br/><br/>This source is used to allow playback from direct HTTP streams (this does not affect direct URL playback for the other sources).

#### llset config source twitch
 - Usage: `,llset config source twitch `

Toggle Twitch source on or off.<br/><br/>This toggle controls the playback of all Twitch related content.

#### llset config source vimeo
 - Usage: `,llset config source vimeo `

Toggle Vimeo source on or off.<br/><br/>This toggle controls the playback of all Vimeo related content.

### llset config port
 - Usage: `,llset config port [port] `

`Dangerous command` Set the managed Lavalink node's connection port.<br/><br/>This port is the port the managed Lavalink node binds to, you should only change this if there is a conflict with the default port because you already have an application using port 2333 on this device.<br/><br/>The value by default is `2333`.

Extended Arg Info
> ### port: int = 2333
> ```
> A number without decimal places.
> ```
## llset java
 - Usage: `,llset java [java_path] `
 - Checks: `has_managed_server`

Change your Java executable path.<br/><br/>This command shouldn't need to be used most of the time, and is only useful if the host machine has conflicting Java versions.<br/><br/>If changing this make sure that the Java executable you set is supported by Audio.<br/>The current supported version is Java 11.<br/><br/>Enter nothing or "java" to reset it back to default.

Extended Arg Info
> ### java_path: str = 'java'
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## llset heapsize
 - Usage: `,llset heapsize [size=5G] `
 - Aliases: `hs, ram, and memory`
 - Checks: `has_managed_server`

Set the managed Lavalink node maximum heap-size.<br/><br/>By default, this value is 50% of available RAM in the host machine represented by [1-1024][M|G] (256M, 256G for example)<br/><br/>This value only represents the maximum amount of RAM allowed to be used at any given point, and does not mean that the managed Lavalink node will always use this amount of RAM.<br/><br/>To reset this value to the default, run the command without any input.

Extended Arg Info
> ### size: str = '5G'
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## llset yaml
 - Usage: `,llset yaml `
 - Aliases: `yml`
 - Checks: `has_managed_server`

Uploads a copy of the application.yml file used by the managed Lavalink node.

## llset info
 - Usage: `,llset info `
 - Aliases: `settings`

Display Lavalink connection settings.

## llset reset
 - Usage: `,llset reset `

Reset all `llset` changes back to their default values.

## llset host
 - Usage: `,llset host [host=localhost] `
 - Checks: `has_unmanaged_server`

Set the Lavalink node host.<br/><br/>This command sets the connection host which Audio will use to connect to an unmanaged Lavalink node.

Extended Arg Info
> ### host: str = 'localhost'
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
# eq
 - Usage: `,eq `
 - Cooldown: `1 per 15.0 seconds`
 - Checks: `bot_can_react and server_only`

Equalizer management.<br/><br/>Band positions are 1-15 and values have a range of -0.25 to 1.0.<br/>Band names are 25, 40, 63, 100, 160, 250, 400, 630, 1k, 1.6k, 2.5k, 4k,<br/>6.3k, 10k, and 16k Hz.<br/>Setting a band value to -0.25 nullifies it while +0.25 is double.

## eq list
 - Usage: `,eq list `

List saved eq presets.

## eq set
 - Usage: `,eq set <band_name_or_position> <band_value> `

Set an eq band with a band number or name and value.<br/><br/>Band positions are 1-15 and values have a range of -0.25 to 1.0.<br/>Band names are 25, 40, 63, 100, 160, 250, 400, 630, 1k, 1.6k, 2.5k, 4k,<br/>6.3k, 10k, and 16k Hz.<br/>Setting a band value to -0.25 nullifies it while +0.25 is double.

Extended Arg Info
> ### band_name_or_position
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
> ### band_value: float
> ```
> A number with or without decimal places.
> ```
## eq delete
 - Usage: `,eq delete <eq_preset> `
 - Aliases: `del and remove`

Delete a saved eq preset.

Extended Arg Info
> ### eq_preset: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## eq save
 - Usage: `,eq save [eq_preset=None] `
 - Cooldown: `1 per 15.0 seconds`

Save the current eq settings to a preset.

Extended Arg Info
> ### eq_preset: str = None
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## eq load
 - Usage: `,eq load <eq_preset> `

Load a saved eq preset.

Extended Arg Info
> ### eq_preset: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## eq reset
 - Usage: `,eq reset `

Reset the eq to 0 across all bands.

# disconnect
 - Usage: `,disconnect `
 - Checks: `server_only`

Disconnect from the voice channel.

# now
 - Usage: `,now `
 - Checks: `bot_can_react and server_only`

Now playing.

# pause
 - Usage: `,pause `
 - Checks: `server_only`

Pause or resume a playing track.

# prev
 - Usage: `,prev `
 - Checks: `server_only`

Skip to the start of the previously played track.

# seek
 - Usage: `,seek <seconds> `
 - Checks: `server_only`

Seek ahead or behind on a track by seconds or to a specific time.<br/><br/>Accepts seconds or a value formatted like 00:00:00 (`hh:mm:ss`) or 00:00 (`mm:ss`).

Extended Arg Info
> ### seconds: Union[int, str]
> ```
> A number without decimal places.
> ```
# shuffle
 - Usage: `,shuffle `
 - Checks: `server_only`

Toggle shuffle.

## shuffle bumped
 - Usage: `,shuffle bumped `
 - Checks: `server_only`

Toggle bumped track shuffle.<br/><br/>Set this to disabled if you wish to avoid bumped songs being shuffled. This takes priority<br/>over `,shuffle`.

# skip
 - Usage: `,skip [skip_to_track=None] `
 - Checks: `server_only`

Skip to the next track, or to a given track number.

Extended Arg Info
> ### skip_to_track: int = None
> ```
> A number without decimal places.
> ```
# stop
 - Usage: `,stop `
 - Checks: `server_only`

Stop playback and clear the queue.

# summon
 - Usage: `,summon `
 - Cooldown: `1 per 15.0 seconds`
 - Checks: `server_only`

Summon the bot to a voice channel.

# volume
 - Usage: `,volume [vol=None] `
 - Checks: `server_only`

Set the volume, 1% - 150%.

Extended Arg Info
> ### vol: int = None
> ```
> A number without decimal places.
> ```
# repeat
 - Usage: `,repeat `
 - Checks: `server_only`

Toggle repeat.

# remove
 - Usage: `,remove <index_or_url> `
 - Checks: `server_only`

Remove a specific track number from the queue.

Extended Arg Info
> ### index_or_url: Union[int, str]
> ```
> A number without decimal places.
> ```
# bump
 - Usage: `,bump <index> `
 - Checks: `server_only`

Bump a track number to the top of the queue.

Extended Arg Info
> ### index: int
> ```
> A number without decimal places.
> ```
# audioset
 - Usage: `,audioset `

Music configuration options.

## audioset maxlength
 - Usage: `,audioset maxlength <seconds> `
 - Restricted to: `MOD`
 - Checks: `server_only`

Max length of a track to queue in seconds, 0 to disable.<br/><br/>Accepts seconds or a value formatted like 00:00:00 (`hh:mm:ss`) or 00:00 (`mm:ss`). Invalid<br/>input will turn the max length setting off.

Extended Arg Info
> ### seconds: Union[int, str]
> ```
> A number without decimal places.
> ```
## audioset status
 - Usage: `,audioset status `
 - Restricted to: `BOT_OWNER`
 - Checks: `server_only`

Enable/disable tracks' titles as status.

## audioset localpath
 - Usage: `,audioset localpath [local_path] `
 - Restricted to: `BOT_OWNER`
 - Checks: `bot_can_react`

Set the localtracks path if the Lavalink.jar is not run from the Audio data folder.<br/><br/>Leave the path blank to reset the path to the default, the Audio data directory.

Extended Arg Info
> ### local_path=None
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## audioset settings
 - Usage: `,audioset settings `
 - Aliases: `info`
 - Checks: `server_only`

Show the current settings.

## audioset youtubeapi
 - Usage: `,audioset youtubeapi `
 - Restricted to: `BOT_OWNER`

Instructions to set the YouTube API key.

## audioset emptydisconnect
 - Usage: `,audioset emptydisconnect <seconds> `
 - Restricted to: `MOD`
 - Checks: `server_only`

Auto-disconnect from channel when bot is alone in it for x seconds, 0 to disable.<br/><br/>`,audioset dc` takes precedence over this setting.

Extended Arg Info
> ### seconds: int
> ```
> A number without decimal places.
> ```
## audioset spotifyapi
 - Usage: `,audioset spotifyapi `
 - Restricted to: `BOT_OWNER`

Instructions to set the Spotify API tokens.

## audioset persistqueue
 - Usage: `,audioset persistqueue `
 - Restricted to: `ADMIN`

Toggle persistent queues.<br/><br/>Persistent queues allows the current queue to be restored when the queue closes.

## audioset notify
 - Usage: `,audioset notify `
 - Restricted to: `MOD`
 - Checks: `server_only`

Toggle track announcement and other bot messages.

## audioset emptypause
 - Usage: `,audioset emptypause <seconds> `
 - Restricted to: `MOD`
 - Checks: `server_only`

Auto-pause after x seconds when room is empty, 0 to disable.

Extended Arg Info
> ### seconds: int
> ```
> A number without decimal places.
> ```
## audioset logs
 - Usage: `,audioset logs `
 - Restricted to: `BOT_OWNER`
 - Checks: `server_only and has_managed_server`

Sends the managed Lavalink node logs to your DMs.

## audioset countrycode
 - Usage: `,audioset countrycode <country> `
 - Restricted to: `MOD`
 - Checks: `server_only`

Set the country code for Spotify searches.

Extended Arg Info
> ### country: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## audioset restart
 - Usage: `,audioset restart `
 - Restricted to: `BOT_OWNER`

Restarts the lavalink connection.

## audioset globaldailyqueue
 - Usage: `,audioset globaldailyqueue `
 - Restricted to: `BOT_OWNER`

Toggle global daily queues.<br/><br/>Global daily queues creates a playlist for all tracks played today.

## audioset lyrics
 - Usage: `,audioset lyrics `
 - Restricted to: `MOD`
 - Checks: `server_only`

Prioritise tracks with lyrics.

## audioset autodeafen
 - Usage: `,audioset autodeafen `
 - Restricted to: `MOD`
 - Checks: `server_only`

Toggle whether the bot will be auto deafened upon joining the voice channel.

## audioset restrictions
 - Usage: `,audioset restrictions `
 - Restricted to: `MOD`

Manages the keyword whitelist and blacklist.

### audioset restrictions whitelist
 - Usage: `,audioset restrictions whitelist `
 - Checks: `server_only`

Manages the keyword whitelist.

#### audioset restrictions whitelist clear
 - Usage: `,audioset restrictions whitelist clear `

Clear all keywords from the whitelist.

#### audioset restrictions whitelist add
 - Usage: `,audioset restrictions whitelist add <keyword> `

Adds a keyword to the whitelist.<br/><br/>If anything is added to whitelist, it will blacklist everything else.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
#### audioset restrictions whitelist list
 - Usage: `,audioset restrictions whitelist list `
 - Checks: `bot_can_react`

List all keywords added to the whitelist.

#### audioset restrictions whitelist delete
 - Usage: `,audioset restrictions whitelist delete <keyword> `
 - Aliases: `del and remove`

Removes a keyword from the whitelist.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
### audioset restrictions global
 - Usage: `,audioset restrictions global `
 - Restricted to: `BOT_OWNER`

Manages the global keyword whitelist/blacklist.

#### audioset restrictions global whitelist
 - Usage: `,audioset restrictions global whitelist `

Manages the global keyword whitelist.

##### audioset restrictions global whitelist list
 - Usage: `,audioset restrictions global whitelist list `
 - Checks: `bot_can_react`

List all keywords added to the whitelist.

##### audioset restrictions global whitelist clear
 - Usage: `,audioset restrictions global whitelist clear `

Clear all keywords from the whitelist.

##### audioset restrictions global whitelist delete
 - Usage: `,audioset restrictions global whitelist delete <keyword> `
 - Aliases: `del and remove`

Removes a keyword from the whitelist.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
##### audioset restrictions global whitelist add
 - Usage: `,audioset restrictions global whitelist add <keyword> `

Adds a keyword to the whitelist.<br/><br/>If anything is added to whitelist, it will blacklist everything else.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
#### audioset restrictions global blacklist
 - Usage: `,audioset restrictions global blacklist `

Manages the global keyword blacklist.

##### audioset restrictions global blacklist clear
 - Usage: `,audioset restrictions global blacklist clear `

Clear all keywords added to the blacklist.

##### audioset restrictions global blacklist list
 - Usage: `,audioset restrictions global blacklist list `
 - Checks: `bot_can_react`

List all keywords added to the blacklist.

##### audioset restrictions global blacklist add
 - Usage: `,audioset restrictions global blacklist add <keyword> `

Adds a keyword to the blacklist.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
##### audioset restrictions global blacklist delete
 - Usage: `,audioset restrictions global blacklist delete <keyword> `
 - Aliases: `del and remove`

Removes a keyword from the blacklist.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
### audioset restrictions blacklist
 - Usage: `,audioset restrictions blacklist `
 - Checks: `server_only`

Manages the keyword blacklist.

#### audioset restrictions blacklist add
 - Usage: `,audioset restrictions blacklist add <keyword> `

Adds a keyword to the blacklist.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
#### audioset restrictions blacklist list
 - Usage: `,audioset restrictions blacklist list `
 - Checks: `bot_can_react`

List all keywords added to the blacklist.

#### audioset restrictions blacklist clear
 - Usage: `,audioset restrictions blacklist clear `

Clear all keywords added to the blacklist.

#### audioset restrictions blacklist delete
 - Usage: `,audioset restrictions blacklist delete <keyword> `
 - Aliases: `del and remove`

Removes a keyword from the blacklist.

Extended Arg Info
> ### keyword: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## audioset dailyqueue
 - Usage: `,audioset dailyqueue `
 - Restricted to: `ADMIN`
 - Checks: `server_only`

Toggle daily queues.<br/><br/>Daily queues creates a playlist for all tracks played today.

## audioset mycountrycode
 - Usage: `,audioset mycountrycode <country> `
 - Checks: `server_only`

Set the country code for Spotify searches.

Extended Arg Info
> ### country: str
> ```
> A single word, if not using slash and multiple words are necessary use a quote e.g "Hello world".
> ```
## audioset thumbnail
 - Usage: `,audioset thumbnail `
 - Restricted to: `MOD`
 - Checks: `server_only`

Toggle displaying a thumbnail on audio messages.

## audioset jukebox
 - Usage: `,audioset jukebox <price> `
 - Restricted to: `MOD`
 - Checks: `server_only`

Set a price for queueing tracks for non-mods, 0 to disable.

Extended Arg Info
> ### price: int
> ```
> A number without decimal places.
> ```
## audioset restrict
 - Usage: `,audioset restrict `
 - Restricted to: `BOT_OWNER`
 - Checks: `server_only`

Toggle the domain restriction on Audio.<br/><br/>When toggled off, users will be able to play songs from non-commercial websites and links.<br/>When toggled on, users are restricted to YouTube, SoundCloud, Vimeo, Twitch, and<br/>Bandcamp links.

## audioset autoplay
 - Usage: `,audioset autoplay `
 - Restricted to: `MOD`
 - Checks: `server_only`

Change auto-play setting.

### audioset autoplay playlist
 - Usage: `,audioset autoplay playlist <playlist_matches> [scope_data] `
 - Checks: `bot_can_react`

Set a playlist to auto-play songs from.<br/><br/>**Usage**:<br/>​ ​ ​ ​ `,audioset autoplay playlist playlist_name_OR_id [args]`<br/><br/>**Args**:<br/>​ ​ ​ ​ The following are all optional:<br/>​ ​ ​ ​ ​ ​ ​ ​ --scope <scope><br/>​ ​ ​ ​ ​ ​ ​ ​ --author [user]<br/>​ ​ ​ ​ ​ ​ ​ ​ --server [server] **Only the bot owner can use this**<br/><br/>**Scope** is one of the following:<br/>    ​Global<br/>​ ​ ​ ​ Guild<br/>​ ​ ​ ​ User<br/><br/>**Author** can be one of the following:<br/>​ ​ ​ ​ User ID<br/>​ ​ ​ ​ User Mention<br/>​ ​ ​ ​ User Name#123<br/><br/>**Guild** can be one of the following:<br/>​ ​ ​ ​ Guild ID<br/>​ ​ ​ ​ Exact server name<br/><br/>Example use:<br/>​ ​ ​ ​ `,audioset autoplay playlist MyGuildPlaylist`<br/>​ ​ ​ ​ `,audioset autoplay playlist MyGlobalPlaylist --scope Global`<br/>​ ​ ​ ​ `,audioset autoplay playlist PersonalPlaylist --scope User --author Draper`

### audioset autoplay reset
 - Usage: `,audioset autoplay reset `

Resets auto-play to the default playlist.

### audioset autoplay toggle
 - Usage: `,audioset autoplay toggle `

Toggle auto-play when there no songs in queue.

## audioset maxvolume
 - Usage: `,audioset maxvolume <max_volume> `
 - Restricted to: `ADMIN`
 - Checks: `server_only`

Set the maximum volume allowed in this server.

Extended Arg Info
> ### max_volume: int
> ```
> A number without decimal places.
> ```
## audioset dc
 - Usage: `,audioset dc `
 - Restricted to: `MOD`
 - Checks: `server_only`

Toggle the bot auto-disconnecting when done playing.<br/><br/>This setting takes precedence over `,audioset emptydisconnect`.

## audioset vote
 - Usage: `,audioset vote <percent> `
 - Restricted to: `MOD`
 - Checks: `server_only`

Percentage needed for non-mods to skip tracks, 0 to disable.

Extended Arg Info
> ### percent: int
> ```
> A number without decimal places.
> ```
## audioset role
 - Usage: `,audioset role <role_name> `
 - Restricted to: `ADMIN`
 - Checks: `server_only`

Set the role to use for DJ mode.

Extended Arg Info
> ### role_name: discord.role.Role
> 
> 
>     1. Lookup by ID.
>     2. Lookup by mention.
>     3. Lookup by name
> 
>     
## audioset cache
 - Usage: `,audioset cache [level] `
 - Restricted to: `BOT_OWNER`

Sets the caching level.<br/><br/>Level can be one of the following:<br/><br/>0: Disables all caching<br/>1: Enables Spotify Cache<br/>2: Enables YouTube Cache<br/>3: Enables Lavalink Cache<br/>5: Enables all Caches<br/><br/>If you wish to disable a specific cache use a negative number.

Extended Arg Info
> ### level: int = None
> ```
> A number without decimal places.
> ```
## audioset dj
 - Usage: `,audioset dj `
 - Restricted to: `ADMIN`
 - Checks: `server_only`

Toggle DJ mode.<br/><br/>DJ mode allows users with the DJ role to use audio commands.

## audioset cacheage
 - Usage: `,audioset cacheage <age> `
 - Restricted to: `BOT_OWNER`

Sets the cache max age.<br/><br/>This commands allows you to set the max number of days before an entry in the cache becomes<br/>invalid.

Extended Arg Info
> ### age: int
> ```
> A number without decimal places.
> ```
