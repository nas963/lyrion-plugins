# nas963 plugins for Lyrion Music Server

One repository file for all my Lyrion Music Server plugins:

```
https://nas963.github.io/lyrion-plugins/repo.xml
```

A GitHub Action merges the `repo.xml` of each plugin (listed in `sources.txt`) every three hours, so a new release shows up here without any manual step.

| Plugin | What it does | Forum |
|---|---|---|
| [Waveform](https://github.com/nas963/lyrion-waveform) | waveforms and dynamic range (DR) of your library in Material Skin | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1844521-announce-waveform-waveforms-and-dynamic-range-dr-in-material-skin) |
| [VU Meter](https://github.com/nas963/lyrion-vumeter) | VU needles, LED bars, scope and spectrum in Material Skin | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1844522-announce-vu-meter-vu-needles-led-bars-scope-and-spectrum-in-material-skin) |
| [Cast Now Playing](https://github.com/nas963/lyrion-cast-nowplaying) | now playing screen on Chromecast / Google TV | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1844528-announce-cast-now-playing-a-now-playing-screen-on-chromecast-google-tv) |
| [AudioCD](https://github.com/nas963/lyrion-cd-plugin) | CD player and ripper (gapless RAM cache, cyanrip, AccurateRip) | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1844534-announce-audiocd-cd-player-and-ripper-for-lms-gapless-cache-accuraterip) |
| [Unified Music](https://github.com/nas963/lyrion-unified-music) | one search for local, Qobuz and TIDAL, daily AI mixes | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1844539-announce-unified-music-one-search-for-local-qobuz-and-tidal-plus-daily-ai-mixes) |
| [AudioIn](https://github.com/nas963/lyrion-audioin-plugin) | listen to and digitize vinyl and cassettes through a sound card on the server | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1845126-announce-audioin-listen-to-and-digitize-vinyl-and-cassettes-with-lms) |
| [Room EQ](https://github.com/nas963/lyrion-roomeq-plugin) | measure your room and correct it per channel through SqueezeDSP | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1847485-announce-room-eq-measure-your-room-and-correct-it-through-squeezedsp) |
| [Signal Path](https://github.com/nas963/lyrion-signal-path) | the signal path from the file to the DAC, with one verdict on the quality, in Material Skin | [thread](https://forums.lyrion.org/forum/user-forums/3rd-party-software/1848363-announce-signal-path-from-the-file-to-the-dac-step-by-step-in-material-skin) |

Each plugin keeps its own `repo.xml` too, so existing installs need no change.

`tools/merge.py` (Python standard library only) does the merge; if a source is temporarily unavailable, its plugins stay as they were.
