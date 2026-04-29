class OghamChat < Formula
  desc "Minimal in-terminal chat app built with Textual"
  homepage "https://github.com/JRiggles/ogham-chat"
  url "https://github.com/JRiggles/ogham-chat/archive/refs/tags/v0.1.0-beta.3.tar.gz"
  sha256 "5453cf205ad3b75c2bceaddba0d1e42e43e4455ad99b2461742c8635506f4857"
  license "MIT"
  head "https://github.com/JRiggles/ogham-chat.git", branch: "main"

  preserve_rpath

  depends_on "python@3.12"

  def install
    python = Formula["python@3.12"].opt_bin/"python3.12"

    system python, "-m", "venv", libexec
    system libexec/"bin/pip", "install", "--upgrade", "pip"
    system libexec/"bin/pip", "install", buildpath

    bin.install_symlink libexec/"bin/ogham"
  end

  test do
    output = shell_output("#{bin}/ogham --help")
    # assert_match "host", output
    # assert_match "join", output
    assert_match "relay", output
  end
end
