<template>
  <BaseChart :option="chartOption" :height="height" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from './BaseChart.vue'

const props = defineProps({
  height: {
    type: String,
    default: '320px'
  }
})

const chartOption = computed(() => ({
  tooltip: {
    trigger: 'axis',
    backgroundColor: 'rgba(15, 23, 42, 0.95)',
    borderColor: 'rgba(139, 92, 246, 0.3)',
    borderWidth: 1,
    textStyle: {
      color: '#e5e7eb',
      fontSize: 13
    },
    padding: 12,
    borderRadius: 8,
    shadowBlur: 10,
    shadowColor: 'rgba(0, 0, 0, 0.3)'
  },
  legend: {
    top: '2%',
    right: '5%',
    textStyle: {
      color: 'rgba(255, 255, 255, 0.7)',
      fontSize: 12,
      fontFamily: 'Inter, sans-serif'
    },
    itemWidth: 16,
    itemHeight: 10,
    borderRadius: 2
  },
  grid: {
    left: '3%',
    right: '3%',
    bottom: '3%',
    top: '15%',
    containLabel: true
  },
  xAxis: {
    type: 'category',
    boundaryGap: false,
    data: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    axisLine: {
      lineStyle: {
        color: 'rgba(255, 255, 255, 0.1)'
      }
    },
    axisTick: {
      show: false
    },
    axisLabel: {
      color: 'rgba(255, 255, 255, 0.5)',
      fontSize: 11,
      fontFamily: 'Inter, sans-serif'
    }
  },
  yAxis: {
    type: 'value',
    axisLine: {
      show: false
    },
    axisTick: {
      show: false
    },
    splitLine: {
      lineStyle: {
        color: 'rgba(255, 255, 255, 0.05)',
        type: 'dashed'
      }
    },
    axisLabel: {
      color: 'rgba(255, 255, 255, 0.4)',
      fontSize: 11,
      fontFamily: 'Inter, sans-serif'
    }
  },
  series: [
    {
      name: 'Completed',
      type: 'line',
      smooth: true,
      data: [85, 92, 78, 95, 88, 102, 98],
      lineStyle: {
        color: '#10b981',
        width: 3,
        shadowBlur: 12,
        shadowColor: 'rgba(16, 185, 129, 0.5)',
        shadowOffsetY: 2
      },
      itemStyle: {
        color: '#10b981',
        borderWidth: 2,
        borderColor: 'rgba(15, 23, 42, 0.8)'
      },
      symbolSize: 8,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(16, 185, 129, 0.3)'
            },
            {
              offset: 1,
              color: 'rgba(16, 185, 129, 0)'
            }
          ]
        }
      }
    },
    {
      name: 'In Progress',
      type: 'line',
      smooth: true,
      data: [45, 52, 48, 55, 58, 62, 65],
      lineStyle: {
        color: '#8b5cf6',
        width: 3,
        shadowBlur: 12,
        shadowColor: 'rgba(139, 92, 246, 0.5)',
        shadowOffsetY: 2
      },
      itemStyle: {
        color: '#8b5cf6',
        borderWidth: 2,
        borderColor: 'rgba(15, 23, 42, 0.8)'
      },
      symbolSize: 8,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(139, 92, 246, 0.25)'
            },
            {
              offset: 1,
              color: 'rgba(139, 92, 246, 0)'
            }
          ]
        }
      }
    },
    {
      name: 'Blocked',
      type: 'line',
      smooth: true,
      data: [12, 8, 15, 10, 7, 5, 3],
      lineStyle: {
        color: '#f59e0b',
        width: 3,
        shadowBlur: 12,
        shadowColor: 'rgba(245, 158, 11, 0.5)',
        shadowOffsetY: 2
      },
      itemStyle: {
        color: '#f59e0b',
        borderWidth: 2,
        borderColor: 'rgba(15, 23, 42, 0.8)'
      },
      symbolSize: 8,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(245, 158, 11, 0.2)'
            },
            {
              offset: 1,
              color: 'rgba(245, 158, 11, 0)'
            }
          ]
        }
      }
    },
    {
      name: 'Cancelled',
      type: 'line',
      smooth: true,
      data: [5, 3, 8, 4, 2, 1, 2],
      lineStyle: {
        color: '#ef4444',
        width: 2,
        type: 'dashed',
        shadowBlur: 8,
        shadowColor: 'rgba(239, 68, 68, 0.4)',
        shadowOffsetY: 2
      },
      itemStyle: {
        color: '#ef4444',
        borderWidth: 2,
        borderColor: 'rgba(15, 23, 42, 0.8)'
      },
      symbolSize: 6,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(239, 68, 68, 0.15)'
            },
            {
              offset: 1,
              color: 'rgba(239, 68, 68, 0)'
            }
          ]
        }
      }
    }
  ]
}))
</script>
