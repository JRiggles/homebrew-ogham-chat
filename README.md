# homebrew-ogham-chat

Homebrew tap for Ogham Chat.

### Main repository:
https://github.com/JRiggles/ogham-chat

## Install

```bash
brew tap jriggles/ogham-chat
brew install ogham-chat
```

## Upgrade

```bash
brew update
brew upgrade ogham-chat
```

## Maintainer Release Workflow

For each new upstream release tag (example: `v0.1.0-beta.2`):

1. Run the VS Code task: `Release bump + audit ogham-chat formula`
2. Enter the new tag when prompted
3. Commit and push the tap changes

The task will:

- update `Formula/ogham-chat.rb` URL + sha256
- run `brew audit --strict --formula jriggles/ogham-chat/ogham-chat`

> [!NOTE]
> this assumes there has been a new tagged release pushed to the main repo
