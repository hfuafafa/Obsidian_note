[obsidian通过GIT插件自动更新到Github 连接问题排查_obsidian推送github服务器超时-CSDN博客](https://blog.csdn.net/weixin_46172181/article/details/151105750)

[Obsidian配置git自动同步教程 - 技术破局站 - 博客园](https://www.cnblogs.com/lvwd/p/19658082)

[【obsidian指南】配置obsidian git插件，实现obsidian数据定时同步到github仓库(Mac电脑)_obsidian github-CSDN博客](https://blog.csdn.net/qq_41653564/article/details/156830834)

[完美解决 git 报错 “fatal: unable to access ‘https://github.com/.../.git‘: Recv failure Connection was rese-CSDN博客](https://blog.csdn.net/qq_43546721/article/details/139506583)

[Obsidian通过github实现同步（Obsidian Git） - 知乎](https://zhuanlan.zhihu.com/p/657924375)

[Obsidian + GitHub：免费同步笔记的完整思路_obsidian github同步-CSDN博客](https://blog.csdn.net/github_25505453/article/details/162130163?spm=1001.2101.3001.6650.3&utm_medium=distribute.pc_relevant.none-task-blog-2%7Edefault%7EYuanLiJiHua%7ECtr-3-162130163-blog-156830834.235%5Ev43%5Epc_blog_bottom_relevance_base2&depth_1-utm_source=distribute.pc_relevant.none-task-blog-2%7Edefault%7EYuanLiJiHua%7ECtr-3-162130163-blog-156830834.235%5Ev43%5Epc_blog_bottom_relevance_base2&utm_relevant_index=5)

[【obsidian指南】配置obsidian git插件，实现obsidian数据定时同步到github仓库(Mac电脑)_obsidian github-CSDN博客](https://blog.csdn.net/qq_41653564/article/details/156830834)


主要参考：
[Obsidian Git 同步教程：GitHub 备份、插件设置和多端拉取完整流程 | FLO.W Obsidian](https://21obsidian.com/blog/obsidian-git-sync)

[（PC端）让Obsidian笔记自动同步：手把手教你配置Git版本控制 - 知乎](https://zhuanlan.zhihu.com/p/1985290741719774200)

[Obsidian配置git自动同步教程 - 技术破局站 - 博客园](https://www.cnblogs.com/lvwd/p/19658082)

两种方式push：git bash 和 插件git

git bash当时调试记录
```

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (master)
$ git config --global --list
fatal: unable to read config file 'C:/Cadence/SPB_Data/.gitconfig': No such file or directory

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (master)
$ git config --global user.name "jianlinYan"

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (master)
$ git config --global user.email "1723638344@qq.com"

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (master)
$ git config --global --list
user.name=jianlinYan
user.email=1723638344@qq.com

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (master)
$ git init
Reinitialized existing Git repository in C:/Users/admin/Documents/Obsidian Vault/.git/

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (master)
$ git branch -m main

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git remote add origin https://github.com/hfuafafa/Obsidian_note.git
error: remote origin already exists.

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git add .^C

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git st
git: 'st' is not a git command. See 'git --help'.

The most similar commands are
        status
        reset
        stage
        stash
g
admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git status
.gitignore  .obsidian/  欢迎.md

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   .obsidian/app.json
        new file:   .obsidian/community-plugins.json
        new file:   .obsidian/core-plugins.json
        new file:   .obsidian/plugins/obsidian-git/data.json
        new file:   .obsidian/plugins/obsidian-git/main.js
        new file:   .obsidian/plugins/obsidian-git/manifest.json
        new file:   .obsidian/plugins/obsidian-git/styles.css
        new file:   "\346\254\242\350\277\216.md"

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   .gitignore

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .obsidian/appearance.json
        .obsidian/graph.json


admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git add .
warning: in the working copy of '.gitignore', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of '.obsidian/graph.json', LF will be replaced by CRLF the next time Git touches it

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git commit -m "Initial commit: Add all vault files"
[main (root-commit) e3bf28c] Initial commit: Add all vault files
 11 files changed, 1297 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 .obsidian/app.json
 create mode 100644 .obsidian/appearance.json
 create mode 100644 .obsidian/community-plugins.json
 create mode 100644 .obsidian/core-plugins.json
 create mode 100644 .obsidian/graph.json
 create mode 100644 .obsidian/plugins/obsidian-git/data.json
 create mode 100644 .obsidian/plugins/obsidian-git/main.js
 create mode 100644 .obsidian/plugins/obsidian-git/manifest.json
 create mode 100644 .obsidian/plugins/obsidian-git/styles.css
 create mode 100644 "\346\254\242\350\277\216.md"

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git push -u origin main
fatal: unable to access 'https://github.com/hfuafafa/Obsidian_note.git/': Recv failure: Connection was aborted

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git remote -v
origin  https://github.com/hfuafafa/Obsidian_note.git (fetch)
origin  https://github.com/hfuafafa/Obsidian_note.git (push)

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ fatal: unable to access 'https://github.com/hfuafafa/Obsidian_note.git/': Recv failure: Connection was aborted
fatal: unable to access 'https://github.com/hfuafafa/Obsidian_note.git/': Recv failure: Connection was aborted
^C

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git config --global --unset http.proxy

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git config --global --unset https.proxy

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git push -u origin main
info: please complete authentication in your browser...
▒▒▒▒▒▒▒▒▒
admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git push -u origin main
Enumerating objects: 15, done.
Counting objects: 100% (15/15), done.
Delta compression using up to 16 threads
Compressing objects: 100% (12/12), done.
Writing objects: 100% (15/15), 225.62 KiB | 4.10 MiB/s, done.
Total 15 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/hfuafafa/Obsidian_note.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ jianlinYan^C



admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ history
    1  git config --global --list
    2  git config --global user.name "jianlinYan"
    3  git config --global user.email "1723638344@qq.com"
    4  git config --global --list
    5  git init
    6  git branch -m main
    7  git remote add origin https://github.com/hfuafafa/Obsidian_note.git
    8  git st
    9  git status
   10  git add .
   11  git commit -m "Initial commit: Add all vault files"
   12  git push -u origin main
   13  git remote -v
   14  git config --global --unset http.proxy
   15  git config --global --unset https.proxy
   16  git push -u origin main
   17  git push -u origin main
   18  history

admin@yanjianlin MINGW64 /c/Users/admin/Documents/Obsidian Vault (main)
$ git config --global --list

```

期间有出现报错--都指向代理![[企业微信截图_17859006632853.png]]

![[企业微信截图_1785900696265.png]]

为什么图片上传不了
告诉我为什么