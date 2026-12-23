export function editStatus(actorId, task, project) {
  if (typeof actorId !== 'string' || !actorId.trim()) return 401
  if (!project?.id || task?.projectId !== project.id) return 403
  if (task.archived === true) return 409
  if (task.archived !== false) return 403
  return actorId === task.authorId || actorId === project.ownerId ? 200 : 403
}
