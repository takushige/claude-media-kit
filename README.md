# claude-media-kit

Claude Code のスキルと道具をまとめた置き場です。クラウドの新しいセッションでも同じ道具が使えるように、環境のセットアップスクリプトがこのリポジトリを取り込みます。

| 中身 | 何をするか |
|---|---|
| `skills/seisaku-hearing` | 「〜を作りたい」と言われたら、作る前に詳細をヒアリングし、分からないことは推測で埋めずに聞く。制作指示書にOKをもらってから作る |
| `CLAUDE-rules.md` | 上のルールを全タブで常に有効にする（`~/.claude/CLAUDE.md` に入る） |
| `skills/free-ai-media` | 無料のAI画像・動画・画風変換・3D・日本語ナレーション（Hugging Face ZeroGPU + edge-tts）、AI高画質化・コマ補間・無料BGMでの仕上げ |
| `skills/cloud-blender` | クラウドでBlenderを必要なときに入れて、Pythonで3Dシーンを作ってレンダリング |
| `tools/upscale.py` | 動画のAI高画質化（Real-ESRGAN、CPU） |
| `tools/interpolate.py` | 動画のAIコマ補間（RIFE 4.9、CPU） |
| `tools/get-models.sh` | 上の2つが使うモデルとPythonパッケージを取得（sha256で確認） |

手で入れるとき:

```bash
git clone --depth 1 https://github.com/takushige/claude-media-kit ~/claude-media-kit && sh ~/claude-media-kit/install.sh
```

自分のパソコン（デスクトップアプリのタブ）で使うとき: Windows は Git Bash、Mac はターミナルで次の1行を実行し、Claude のタブを新しく開き直します。
このキットに加えて、ありきたりなサイトを避けるデザインスキル（taste-skill）とアニメーションのスキル（Emil Kowalski）も入ります。

```bash
curl -fsSL https://raw.githubusercontent.com/takushige/claude-media-kit/main/pc-setup.sh | sh
```

モデルのライセンス: Real-ESRGAN (BSD-3-Clause), RIFE (MIT)。
