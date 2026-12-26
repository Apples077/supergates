# superGates

**A firewall between AI agents and their tools.**

superGates is a dedicated layer that sits between an AI agent and the outside
world, enforcing rules regardless of what the model "wants" to do.

Before an agent can complete a task, superGates:

1. **Intercepts** the request
2. **Checks** the tool and its details, such as the file path or email address
3. **Applies policy:** allow, block, or ask a human to confirm
4. **Logs** the decision

> **Status:** early prototype, and open to everyone. Try it, break it, and help
> make it strong enough to protect real systems. It isn't ready for that yet.

## Get your AI agent tested for free

I'm looking for atleast 3 people building AI agents in Python.

I'll test your agent against common attacks, like hidden instructions and
risky tool calls, using fake data on a test copy. You get a private report of
what got through, with and without superGates.

**You need:** an agent you own, or have permission to test, and a test copy
with no real data or live accounts.

Interested?Email me at: [monyane.simple@gmail.com]
and tell me in a line or two what your agent does. You can also
[open an issue](https://github.com/Apples077/supergates/issues/new?title=Test%20my%20agent),
but issues are public. Either way, please don't send keys, passwords or
real customer data.