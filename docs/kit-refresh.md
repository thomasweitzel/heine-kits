# Automatic kit refresh

## Status

This is a proposed design. The collection does not yet refresh submodules
automatically or publish a gallery. The contributor workflow remains the one
described in [CONTRIBUTING.md](../CONTRIBUTING.md).

## Goal

After a community kit's initial submission, its owner maintains the kit in
their own repository. The collection automatically discovers published updates
and records them without asking the owner to submit another pull request. Each
collection revision still records an exact commit for every community kit.

The kit owner is responsible for reviewing and maintaining the kit, including
its reference site, demo, screenshot, and compatibility declaration. The
refresh does not add a second review process in the collection.

## Proposed workflow

A scheduled Forgejo Actions workflow, also runnable by a maintainer, examines
the registered kit submodules. It fetches each upstream independently and
compares its selected branch's commit with the commit recorded on the
collection's default branch. The default is the upstream repository's default
branch; `.gitmodules` can name another branch when the owner requests it.

When one or more references have changed, the workflow creates a collection
commit containing the new submodule references and pushes it directly to the
collection's default branch. It does not open internal pull requests or
require a kit owner to take action. A run with no changes creates no commit.

The commit records the exact fetched revisions. If an upstream moves again
during the run, a later run can pick up its newer revision. If the collection
branch advances before the push, the workflow must not force-push: it fetches
the new base and retries from there. A retry must not overwrite unrelated
changes to the collection.

## Failures and reporting

Each kit is fetched independently. If an upstream cannot be fetched, the run
reports the repository and error and retains that kit's previous reference.
Other kits can still be updated. The run records which references changed and
their old and new commit IDs, as well as any failures. A later run retries
failed fetches.

The refresh reports Git and publication failures through the workflow run. It
does not automatically create issues or notify kit owners. It does not build
or review a kit as a condition for advancing its reference; maintaining and
checking published kit revisions is the kit owner's responsibility. A kit
whose reference site needs an external renderer therefore does not block the
refresh because the runner lacks that renderer.

If a kit no longer fulfills the collection's requirements, maintainers can
remove it according to the policy in [CONTRIBUTING.md](../CONTRIBUTING.md).
A transient fetch failure alone does not trigger automatic removal.

## Implementation boundaries

- Heine remains independent of the collection and does not fetch kits.
- The refresh operates only on registered community submodules. It does not
  replace files in ordinary kit directories or under `wip/`.
- A failed upstream does not prevent other kits from being refreshed.
- A push failure is reported; it is not described as a published update.
- The target branch, runner, refresh interval, and credentials must be
  configured and documented when the workflow is implemented.

Forgejo Actions supports scheduled workflows, but a suitable runner must be
available to the repository. The installed Forgejo version and its runner
configuration must be checked before choosing workflow syntax or credentials.
See the [Forgejo Actions guide](https://forgejo.org/docs/latest/user/actions/overview/)
and [workflow reference](https://forgejo.org/docs/latest/user/actions/reference/).

## Verification before enabling

Exercise the implementation with local Git repositories representing two
kits. Check unchanged and updated commits, a configured non-default branch,
an unavailable upstream, repeated runs, a failed push, and a collection branch
that advances during a run. Verify that successful updates remain independent,
each published reference is the selected upstream commit, and no unrelated
collection changes are lost. Test the workflow against the actual Forgejo
instance before enabling its schedule.
