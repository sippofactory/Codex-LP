# シンプルLP（静的サイト）

## 1) ローカルで確認する

```powershell
# PowerShell の場合（/d は不要）
cd D:\codex\hello\lp
python -m http.server 8080
```

```cmd
REM コマンドプロンプト (cmd.exe) の場合
cd /d D:\codex\hello\lp
python -m http.server 8080
```

ブラウザで `http://localhost:8080` を開くと表示できます。

## 2) Netlify で自動デプロイする（GitHub連携）

このプロジェクトは `D:\codex\hello\netlify.toml` を用意済みです。  
Netlify側で公開ディレクトリを手入力しなくても、`lp` が自動で公開対象になります。

1. GitHubで新しいリポジトリ（例: `Codex-LP`）を作成します。
2. ローカルからGitHubへPushします。

```powershell
cd D:\codex\hello
git add netlify.toml lp
git commit -m "Add LP and Netlify config"
git branch -M main
git remote add origin <GitHubリポジトリURL>
git push -u origin main
```

3. Netlifyで `Add new site` > `Import an existing project` を選択します。
4. GitHubを接続し、上記リポジトリを選択します。
5. `Deploy site` を実行します（`netlify.toml` があるため通常は追加設定不要）。
6. 以後は `main` へのPushごとに自動デプロイされます。

## 3) ファイル構成

- `index.html`
- `styles.css`
