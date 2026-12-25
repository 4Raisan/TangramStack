export async function accessible(store, projectId, userId) {
  if (!userId || !projectId) return null
  const project = await store.project(projectId)
  if (!project || project.id !== projectId || await store.blocked(projectId, userId)) {
    return null
  }
  if (project.ownerId === userId) return project
  const member = await store.membership(projectId, userId)
  return member?.userId === userId && member.projectId === projectId &&
    member.status === 'accepted' ? project : null
}
