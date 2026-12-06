        # Single change from the original: use the helper that drops
        # empty [White ""] / [Black ""] tags before uploading.
        pgn_text = self._export_game_pgn(self.game)

        try:
            response = requests.post(
                "https://lichess.org/api/import",
                data={"pgn": pgn_text},
                headers={
                    "User-Agent": "MyChessApp/1.0",
                    "Accept": "application/json",
                },
                timeout=10,
            )
            response.raise_for_status()
            result = response.json()
        except Exception as e:
            QMessageBox.warning(self, "Share to Lichess",
                                f"Upload failed:\n{e}")
            return

        url = result.get("url")
        if not url:
            QMessageBox.warning(self, "Share to Lichess",
                                "Lichess didn't return a link.")
            return

        QDesktopServices.openUrl(QUrl(url))
